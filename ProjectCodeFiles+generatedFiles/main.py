
from databasedb import create_tables
from databasedb import insert_default_users

def main():
    create_tables()
    insert_default_users()

    print("Secure Exam Paper Distribution System Started")

if __name__== "__main__":
    main()