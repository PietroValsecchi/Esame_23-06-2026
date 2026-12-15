from dataclasses import dataclass
from model.user import User
from datetime import datetime
@dataclass
class Review:
    user_id: int

@dataclass
class Review:
    review_id : str
    business_id : str
    user_id : User
    stars : int
    review_date : datetime
    votes_funny : int
    votes_useful : int
    votes_cool : int
    review_text : str

    def __str__(self):
       return f"{self.review_id} - {self.user_id}: {self.stars}"