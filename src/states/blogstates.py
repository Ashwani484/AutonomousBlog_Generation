from typing import TypedDict
from pydantic import BaseModel,Field

#to define he title of the blog and content of the blog
class Blog(BaseModel):
    title:str=Field(description="the title of the blog post")
    content:str=Field(description="The main content of the blog post")


#blow class structure defines the vaiables like what would be topic, blog and language
class BlogState(TypedDict):
    topic:str
    blog:Blog
    current_language:str
