import os
from supabase import create_client, Client

url: str = os.environ.get("SUPABASE_URL")
key: str = os.environ.get("SUPABASE_SERVICE_KEY")
supabase: Client = create_client(url, key)

def actualizar_estadisticas():
    response = supabase.table("canciones").select("*").execute()
    canciones = response.data

    for cancion in canciones:
        spotify_id = cancion["spotify_id"]
        
        nuevos_streams = 1500000 
        
        streams_previos = cancion["streams_totales"]
        diferencia = nuevos_streams - streams_previos if streams_previos > 0 else 0

        supabase.table("canciones").update({
            "streams_totales": nuevos_streams,
            "streams_ayer": diferencia
        }).eq("spotify_id", spotify_id).execute()

if __name__ == "__main__":
    actualizar_estadisticas()
