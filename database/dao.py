from database.DB_connect import DBConnect
from model.review import Review
from model.user import User

class Dao:
    def __init__(self):
        pass

    @staticmethod
    def read_all_users():
        print("Executing read from database using SQL query")

        results = []
        cnx = DBConnect.get_connection()

        if cnx is None:
            print("Connection failed")
            return None

        cursor = cnx.cursor(dictionary=True)

        query = """ SELECT * FROM Users """

        cursor.execute(query)

        for row in cursor:
            user = User(
                row["user_id"],
                row["votes_funny"],
                row["votes_useful"],
                row["votes_cool"],
                row["name"],
                row["average_stars"],
                row["review_count"]
            )

            results.append(user)

        cursor.close()
        cnx.close()

        return results


    @staticmethod
    def get_utente(valore):
        cnx = DBConnect.get_connection()
        if cnx is None:
            print("Connection failed")
            return None
        cursor = cnx.cursor(dictionary=True)
        query =  """SELECT *
                    FROM reviews 
                    GROUP BY user_id 
                    HAVING COUNT(DISTINCT business_id)>=%s"""
        cursor.execute(query, (valore,))
        risultato = {}
        for row in cursor:
            review = Review(**row)
            risultato[review.user_id] = review
        cursor.close()
        cnx.close()
        return risultato

    @staticmethod
    def get_user_connessi(nodo):
        cnx = DBConnect.get_connection()
        if cnx is None:
            print("Connection failed")
            return None
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT r2.user_id, count(*) as p
                    FROM reviews r1, reviews r2
                    WHERE r1.user_id = %s and r1.business_id=r2.business_id and r1.user_id<r2.user_id
                    GROUP BY r2.user_id"""
        cursor.execute(query, (nodo,))
        risultato = {}
        for row in cursor:
            risultato[row["user_id"]] = row["p"]
        cursor.close()
        cnx.close()
        return risultato


