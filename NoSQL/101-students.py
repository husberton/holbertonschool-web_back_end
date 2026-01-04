#!/usr/bin/env python3
"""Mosdfasdfsd"""


def top_students(mongo_collection):
    """Find top score students"""
    return mongo_collection.aggregate([
        {
            '$project': {
                'name': '$name',
                'averageScore': {
                    '$avg': "$topics.score"
                }
            }
        },
        {
            '$sort': {
                "averageScore": -1
            }
        }
    ])
