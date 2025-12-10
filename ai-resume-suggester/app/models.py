from . import mongo

def users_collection():
    return mongo["users"]

def resumes_collection():
    return mongo["resumes"]
