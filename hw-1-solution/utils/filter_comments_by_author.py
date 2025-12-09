from models.comment import Comment
from models.user import User

def filter_comments_by_author(comments: list[Comment], author: User) -> list[Comment]:
    return [p for p in comments if p.author_id == author.id]