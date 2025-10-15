import sqlite3

class Database:

    def __init__(self, db_name: str):
        self._con = None
        try:
            self._con = sqlite3.connect(f"{db_name}.db")
        except sqlite3.Error as e:
            print(f"Database error occurred: {e}")
            raise sqlite3.Error(f"Failed to initialize database '{db_name}.db': {e}") from e

    def query(
            self, 
            query: str, 
            params: tuple = (), 
            fetch_option: str = "all", 
            many_size: int = 50
            ):
        cur = self._con.cursor()
        try:
            res = cur.execute(query, params)
        except sqlite3.Error as err:
            print(err)
            return -1
        else:
            match fetch_option:
                case "all":
                    return res.fetchall()
                case "many":
                    return res.fetchmany(many_size)
                case "one":
                    return res.fetchone()
                case _:
                    return -1
        finally:
            cur.close()

    def execute(self, query: str, params: tuple = ()):
        cur = self._con.cursor()
        try:
            cur.execute(query, params)
            self._con.commit()
            return cur.rowcount
        except sqlite3.Error as err:
            print(err)
            return -1
        finally:
            cur.close()


    def execute_many(self, query: str, data: list[tuple]):
        cur = self._con.cursor()
        try:
            cur.executemany(query, data)
            self._con.commit()
            return cur.rowcount
        except sqlite3.Error as err:
            print(err)
            return -1
        finally:
            cur.close()



    def close_connection(self) -> None:
        self._con.close()



