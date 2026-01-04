#!/usr/bin/env python3
"""dsfadds"""

def update_topics(mongo_collection, name, topics):
    """UasdfsdfDB."""
    mongo_collection.update_many({"name": name}, {"$set": {"topics": topics}})
