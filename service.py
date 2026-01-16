from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_users_all(request: Request, db: Session):

    query = db.query(models.Users)

    all = query.all()
    all = [new_data.to_dict() for new_data in all] if all else all

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"all": all},
    }
    return res


async def post_user(request: Request, db: Session, raw_data: schemas.PostUser):
    name: str = raw_data.name
    email: str = raw_data.email

    record_to_be_added = {"name": name, "email": email}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    insert_a_records = new_users.to_dict()

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"insert_a_records": insert_a_records},
    }
    return res
