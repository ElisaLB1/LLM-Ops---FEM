import os
from dotenv import load_dotenv
from google.cloud import aiplatform, storage
from google.api_core import exceptions

# Charge env varibales from .env
load_dotenv()

def test_gcp_setup():
    """
    Teste la configuration de l'environnement GCP en initialisant Vertex AI
    et en vérifiant l'accès à un bucket Google Cloud Storage.
    """
    print("Début du test de configuration GCP...")

    # load env variables
    project_id = os.getenv("GCP_PROJECT_ID")
    region = os.getenv("GCP_REGION")
    bucket_name = os.getenv("GCP_BUCKET_NAME")

    if not all([project_id, region, bucket_name]):
        print("Erreur : Assurez-vous que GCP_PROJECT_ID, GCP_REGION, et GCP_BUCKET_NAME sont définis dans votre fichier .env")
        return

    print(f"  -> Projet ID: {project_id}")
    print(f"  -> Région: {region}")
    print(f"  -> Nom du Bucket: {bucket_name}")

    # Vertex AI Init
    try:
        print("\nInitialisation de Vertex AI...")
        aiplatform.init(project=project_id, location=region)
        print("  -> Succès : Le client Vertex AI a été initialisé correctement.")
    except Exception as e:
        print(f"  -> Erreur lors de l'initialisation de Vertex AI : {e}")
        print("     Veuillez vérifier que l'API Vertex AI est activée et que vous avez les bonnes permissions.")
        return

    # 3. Tester l'accès au bucket GCS
    try:
        print("\nVérification de l'accès au bucket GCS...")
        storage_client = storage.Client(project=project_id)
        bucket = storage_client.get_bucket(bucket_name)
        print(f"  -> Succès : L'accès au bucket '{bucket.name}' est confirmé.")
        
        # Optionnel : Lister quelques objets dans le bucket
        print("     -> Liste des 5 premiers objets (si présents) :")
        blobs = list(bucket.list_blobs(max_results=5))
        if not blobs:
            print("        Le bucket est vide.")
        else:
            for blob in blobs:
                print(f"        - {blob.name}")

    except exceptions.NotFound:
        print(f"  -> Erreur : Le bucket '{bucket_name}' n'a pas été trouvé.")
        print("     Veuillez vérifier que le nom du bucket est correct et qu'il existe bien dans votre projet.")
    except exceptions.Forbidden as e:
        print(f"  -> Erreur : Accès refusé au bucket '{bucket_name}'.")
        print(f"     Détails : {e}")
        print("     Veuillez vérifier les permissions IAM (ex: 'Storage Object Viewer').")
    except Exception as e:
        print(f"  -> Une erreur inattendue est survenue lors de l'accès à GCS : {e}")

    print("\nTest de configuration GCP terminé.")

if __name__ == "__main__":
    test_gcp_setup()
