import pymongo

def connect_to_mongo():
    client = pymongo.MongoClient("mongodb+srv://lien:")
    db = client['certificats']
    return db

def find_student_by_cne(cne):
    db = connect_to_mongo()
    collection = db['etudiants']
    student = collection.find_one({"CNE": cne})
    return student
