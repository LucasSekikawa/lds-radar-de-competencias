# imports
from datetime import date
import os
from dotenv import load_dotenv
from supabase import create_client

# --------------------------------------------------------------
# Funções para criação e inserção no DB
# --------------------------------------------------------------
def create_supabase(sup_url, sup_key, sup_email, sup_password):
  supabase = create_client(
    sup_url,
    sup_key
  )

  supabase.auth.sign_in_with_password({
    "email": sup_email,
    "password": sup_password
  })

  return supabase

def sup_insert(db, db_name, vacancy):
  response = db.table(db_name).insert(vacancy).execute()
  return response
  
def main():
	# ---------------------------------
	# Exemplo de inserção de dados
	# ---------------------------------
	vac = {
		"job_id": 3,
		"company": "Ifood",
		"description":"Nhame Nhame comida",
		"publication": date(2026, 12, 22).isoformat(),
		"work_model": "Hibrido",
		"location": "Sao Paulo",
		"source": "Infojobs",
		"url": "www.ifood.com"
	}

	# Carrega valores do .env
	load_dotenv()
	sup_url = os.getenv("SUPABASE_URL")
	sup_key = os.getenv("SUPABASE_KEY")
	sup_email = os.getenv("SUPABASE_EMAIL")
	sup_password = os.getenv("SUPABASE_PASSWORD")

	db_name = "vagas"

	sup = create_supabase(sup_url, sup_key, sup_email, sup_password)
	sup_insert(sup, db_name, vac)

if __name__ == "__main__":
	main()
