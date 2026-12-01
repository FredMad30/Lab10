from database.DB_connect import DBConnect
from model.banca import Banca
from model.filiale import Filiale
from model.bonifico import Bonifico


class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """

    @staticmethod
    def get_all_banche() -> list[Banca]:
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore di connessione al database")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = "SELECT id, codice, nome FROM banca"
        try:
            cursor.execute(query)
            for row in cursor:
                result.append(Banca(row["id"], row["codice"], row["nome"]))
        except Exception as e:
            print(f"Errore in get_all_banche: {e}")
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_all_filiali() -> dict[int, Filiale]:
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("Errore di connessione al database")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = "SELECT id, codice, nome, citta, provincia, latitudine, longitudine FROM filiale"
        try:
            cursor.execute(query)
            for row in cursor:
                f = Filiale(
                    row["id"],
                    row["codice"],
                    row["nome"],
                    row["citta"],
                    row["provincia"],
                    row["latitudine"],
                    row["longitudine"],
                )
                result[f.id] = f
        except Exception as e:
            print(f"Errore in get_all_filiali: {e}")
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_all_bonifici() -> list[Bonifico]:
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore di connessione al database")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = """
            SELECT id, id_banca, codice_operazione, id_filiale_origine,
                   id_filiale_destinazione, data_disposizione, commissione,
                   data_accredito, importo
            FROM bonifico
        """
        try:
            cursor.execute(query)
            for row in cursor:
                result.append(
                    Bonifico(
                        row["id"],
                        row["id_banca"],
                        row["codice_operazione"],
                        row["id_filiale_origine"],
                        row["id_filiale_destinazione"],
                        row["data_disposizione"],
                        row["commissione"],
                        row["data_accredito"],
                        row["importo"],
                    )
                )
        except Exception as e:
            print(f"Errore in get_all_bonifici: {e}")
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_collegamenti(filiali_map: dict[int, Filiale]) -> list[tuple[Filiale, Filiale, float]]:
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore di connessione al database")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = """
            SELECT
                LEAST(id_filiale_origine, id_filiale_destinazione) AS f1_id,
                GREATEST(id_filiale_origine, id_filiale_destinazione) AS f2_id,
                SUM(importo) AS somma_importi,
                COUNT(*) AS num_bonifici
            FROM bonifico
            WHERE id_filiale_origine IS NOT NULL
              AND id_filiale_destinazione IS NOT NULL
              AND id_filiale_origine <> id_filiale_destinazione
            GROUP BY f1_id, f2_id
        """
        try:
            cursor.execute(query)
            for row in cursor:
                f1 = filiali_map.get(row["f1_id"])
                f2 = filiali_map.get(row["f2_id"])
                if f1 is not None and f2 is not None and row["num_bonifici"] > 0:
                    valore_medio = float(row["somma_importi"]) / int(row["num_bonifici"])
                    result.append((f1, f2, valore_medio))
        except Exception as e:
            print(f"Errore in get_collegamenti: {e}")
        finally:
            cursor.close()
            cnx.close()

        return result