from langchain.tools import tool
from typing import Dict, List, Optional
from datetime import datetime
import json
from sqlalchemy.orm import Session
from models import Interaction, HCP
from database import SessionLocal

# Tool 1: Log Interaction (REQUIRED)
@tool
def log_interaction_tool(
    hcp_name: str,
    interaction_type: str,
    notes: str,
    products_discussed: str = "",
    interaction_date: str = None
) -> Dict:
    """
    Log a new interaction with a Healthcare Professional (HCP).
    
    Args:
        hcp_name: Name of the HCP
        interaction_type: Type of interaction (Visit, Call, Email, Conference)
        notes: Detailed notes about the interaction
        products_discussed: Comma-separated list of products discussed
        interaction_date: Date of interaction (YYYY-MM-DD format), defaults to today
    
    Returns:
        Dictionary with interaction details and ID
    """
    db = SessionLocal()
    try:
        # Parse products
        products_list = [p.strip() for p in products_discussed.split(",")] if products_discussed else []
        
        # Parse date
        if interaction_date:
            try:
                int_date = datetime.strptime(interaction_date, "%Y-%m-%d")
            except:
                int_date = datetime.utcnow()
        else:
            int_date = datetime.utcnow()
        
        # Get or create HCP
        hcp = db.query(HCP).filter(HCP.name == hcp_name).first()
        if not hcp:
            hcp = HCP(name=hcp_name)
            db.add(hcp)
            db.commit()
            db.refresh(hcp)
        
        # Create interaction
        interaction = Interaction(
            hcp_id=hcp.id,
            hcp_name=hcp_name,
            interaction_date=int_date,
            interaction_type=interaction_type,
            products_discussed=products_list,
            notes=notes,
            created_by="sales_rep"
        )
        
        db.add(interaction)
        db.commit()
        db.refresh(interaction)
        
        return {
            "success": True,
            "interaction_id": interaction.id,
            "hcp_name": hcp_name,
            "interaction_type": interaction_type,
            "date": int_date.strftime("%Y-%m-%d"),
            "message": f"Successfully logged interaction with {hcp_name}"
        }
    except Exception as e:
        db.rollback()
        return {
            "success": False,
            "error": str(e),
            "message": "Failed to log interaction"
        }
    finally:
        db.close()


# Tool 2: Edit Interaction (REQUIRED)
@tool
def edit_interaction_tool(
    interaction_id: int,
    notes: str = None,
    interaction_type: str = None,
    products_discussed: str = None,
    follow_up_required: str = None
) -> Dict:
    """
    Edit an existing interaction record.
    
    Args:
        interaction_id: ID of the interaction to edit
        notes: Updated notes (optional)
        interaction_type: Updated interaction type (optional)
        products_discussed: Updated comma-separated products (optional)
        follow_up_required: Whether follow-up is needed (Yes/No, optional)
    
    Returns:
        Dictionary with updated interaction details
    """
    db = SessionLocal()
    try:
        interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
        
        if not interaction:
            return {
                "success": False,
                "message": f"Interaction with ID {interaction_id} not found"
            }
        
        # Update fields if provided
        if notes:
            interaction.notes = notes
        if interaction_type:
            interaction.interaction_type = interaction_type
        if products_discussed:
            interaction.products_discussed = [p.strip() for p in products_discussed.split(",")]
        if follow_up_required:
            interaction.follow_up_required = follow_up_required
        
        interaction.updated_at = datetime.utcnow()
        
        db.commit()
        db.refresh(interaction)
        
        return {
            "success": True,
            "interaction_id": interaction.id,
            "hcp_name": interaction.hcp_name,
            "updated_fields": {
                "notes": notes is not None,
                "interaction_type": interaction_type is not None,
                "products_discussed": products_discussed is not None,
                "follow_up_required": follow_up_required is not None
            },
            "message": f"Successfully updated interaction {interaction_id}"
        }
    except Exception as e:
        db.rollback()
        return {
            "success": False,
            "error": str(e),
            "message": "Failed to edit interaction"
        }
    finally:
        db.close()


# Tool 3: Search Interactions
@tool
def search_interactions_tool(
    hcp_name: str = None,
    interaction_type: str = None,
    date_from: str = None,
    date_to: str = None,
    limit: int = 10
) -> Dict:
    """
    Search for interactions based on various criteria.
    
    Args:
        hcp_name: Filter by HCP name (partial match)
        interaction_type: Filter by interaction type
        date_from: Start date (YYYY-MM-DD format)
        date_to: End date (YYYY-MM-DD format)
        limit: Maximum number of results (default 10)
    
    Returns:
        Dictionary with list of matching interactions
    """
    db = SessionLocal()
    try:
        query = db.query(Interaction)
        
        # Apply filters
        if hcp_name:
            query = query.filter(Interaction.hcp_name.ilike(f"%{hcp_name}%"))
        
        if interaction_type:
            query = query.filter(Interaction.interaction_type == interaction_type)
        
        if date_from:
            start_date = datetime.strptime(date_from, "%Y-%m-%d")
            query = query.filter(Interaction.interaction_date >= start_date)
        
        if date_to:
            end_date = datetime.strptime(date_to, "%Y-%m-%d")
            query = query.filter(Interaction.interaction_date <= end_date)
        
        # Order by most recent first
        query = query.order_by(Interaction.interaction_date.desc())
        
        # Limit results
        interactions = query.limit(limit).all()
        
        results = []
        for interaction in interactions:
            results.append({
                "id": interaction.id,
                "hcp_name": interaction.hcp_name,
                "interaction_type": interaction.interaction_type,
                "date": interaction.interaction_date.strftime("%Y-%m-%d"),
                "products": interaction.products_discussed or [],
                "notes": interaction.notes[:100] + "..." if len(interaction.notes) > 100 else interaction.notes
            })
        
        return {
            "success": True,
            "count": len(results),
            "interactions": results,
            "message": f"Found {len(results)} interaction(s)"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "message": "Failed to search interactions"
        }
    finally:
        db.close()


# Tool 4: Get HCP Profile
@tool
def get_hcp_profile_tool(hcp_name: str) -> Dict:
    """
    Retrieve detailed profile information for a Healthcare Professional.
    
    Args:
        hcp_name: Name of the HCP to look up
    
    Returns:
        Dictionary with HCP profile details and interaction history
    """
    db = SessionLocal()
    try:
        hcp = db.query(HCP).filter(HCP.name.ilike(f"%{hcp_name}%")).first()
        
        if not hcp:
            return {
                "success": False,
                "message": f"HCP '{hcp_name}' not found in database"
            }
        
        # Get interaction history
        interactions = db.query(Interaction).filter(
            Interaction.hcp_id == hcp.id
        ).order_by(Interaction.interaction_date.desc()).limit(5).all()
        
        interaction_summary = []
        for interaction in interactions:
            interaction_summary.append({
                "date": interaction.interaction_date.strftime("%Y-%m-%d"),
                "type": interaction.interaction_type,
                "products": interaction.products_discussed or []
            })
        
        return {
            "success": True,
            "hcp_id": hcp.id,
            "name": hcp.name,
            "specialty": hcp.specialty or "Not specified",
            "hospital": hcp.hospital or "Not specified",
            "email": hcp.email or "Not specified",
            "phone": hcp.phone or "Not specified",
            "total_interactions": len(interactions),
            "recent_interactions": interaction_summary,
            "message": f"Retrieved profile for {hcp.name}"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "message": "Failed to retrieve HCP profile"
        }
    finally:
        db.close()


# Tool 5: Generate Summary
@tool
def generate_summary_tool(interaction_id: int) -> Dict:
    """
    Generate an AI-powered summary of an interaction, including sentiment analysis.
    
    Args:
        interaction_id: ID of the interaction to summarize
    
    Returns:
        Dictionary with generated summary and sentiment
    """
    db = SessionLocal()
    try:
        interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
        
        if not interaction:
            return {
                "success": False,
                "message": f"Interaction with ID {interaction_id} not found"
            }
        
        # Simple rule-based summary generation
        # In production, this would use an LLM for better summaries
        notes_lower = interaction.notes.lower()
        
        # Sentiment analysis (simple keyword-based)
        positive_words = ["great", "excellent", "interested", "positive", "good", "satisfied", "happy"]
        negative_words = ["concerned", "unhappy", "issue", "problem", "negative", "disappointed"]
        
        positive_count = sum(1 for word in positive_words if word in notes_lower)
        negative_count = sum(1 for word in negative_words if word in notes_lower)
        
        if positive_count > negative_count:
            sentiment = "Positive"
        elif negative_count > positive_count:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"
        
        # Generate summary
        products_str = ", ".join(interaction.products_discussed) if interaction.products_discussed else "no specific products"
        summary = f"{interaction.interaction_type} with {interaction.hcp_name} on {interaction.interaction_date.strftime('%Y-%m-%d')}. Discussed {products_str}. "
        
        if len(interaction.notes) > 100:
            summary += interaction.notes[:100] + "..."
        else:
            summary += interaction.notes
        
        # Update interaction with summary and sentiment
        interaction.summary = summary
        interaction.sentiment = sentiment
        interaction.updated_at = datetime.utcnow()
        
        db.commit()
        
        return {
            "success": True,
            "interaction_id": interaction_id,
            "summary": summary,
            "sentiment": sentiment,
            "message": f"Generated summary for interaction {interaction_id}"
        }
    except Exception as e:
        db.rollback()
        return {
            "success": False,
            "error": str(e),
            "message": "Failed to generate summary"
        }
    finally:
        db.close()


# Export all tools
all_tools = [
    log_interaction_tool,
    edit_interaction_tool,
    search_interactions_tool,
    get_hcp_profile_tool,
    generate_summary_tool
]
