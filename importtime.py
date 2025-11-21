import time
import requests
import json
from datetime import datetime


API_URL = "http://localhost:5156/api/v1/Sessions"


is_studying = False
start_time = 0

def format_duration(seconds):
    m, s = divmod(seconds, 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"

def send_data_to_api(duration_seconds):
   
    duration_minutes = max(1, int(duration_seconds / 60))
    
    payload = {
        "topic": "Estudo IoT via Python Simulator",
        "durationMinutes": duration_minutes,
        "isCompleted": True
       
    }

    print(f"\n[IoT] Enviando dados para {API_URL}...")
    print(f"[IoT] Payload: {json.dumps(payload, indent=2)}")

    try:
        headers = {'Content-Type': 'application/json'}
       
        response = requests.post(API_URL, json=payload, headers=headers, verify=False)
        
        if response.status_code in [200, 201]:
            print(f"[IoT] SUCESSO! Sessão registrada. ID: {response.json().get('id')}")
        else:
            print(f"[IoT] ERRO API: {response.status_code} - {response.text}")
            
    except Exception as e:
        print(f"[IoT] FALHA DE CONEXÃO: {e}")
        print("Dica: Verifique se a API .NET está rodando.")

def main():
    global is_studying, start_time
    
    print("========================================")
    print("   ReSkill+ IoT Device Simulator (CLI)  ")
    print("========================================")
    print("Comandos:")
    print(" [1] INICIAR Estudo (Botão Verde)")
    print(" [2] PARAR Estudo (Botão Vermelho)")
    print(" [0] Sair")
    print("========================================")

    while True:
        if is_studying:
            elapsed = int(time.time() - start_time)
            print(f"\r[STATUS] Estudando... Tempo: {format_duration(elapsed)}", end="", flush=True)
            time.sleep(0.5) 
           
            pass

        try:
         
            choice = input("\n\nEscolha uma ação: ")
            
            if choice == '1':
                if not is_studying:
                    is_studying = True
                    start_time = time.time()
                    print("\n>>> LED AZUL: ON | Cronômetro INICIADO <<<")
                else:
                    print("\n[!] Já existe uma sessão em andamento!")

            elif choice == '2':
                if is_studying:
                    is_studying = False
                    duration = int(time.time() - start_time)
                    print(f"\n\n>>> LED AZUL: OFF | Sessão Finalizada: {format_duration(duration)}")
                    
                    if duration > 0:
                        send_data_to_api(duration)
                    else:
                        print("[!] Tempo muito curto, descartado.")
                else:
                    print("\n[!] Nenhuma sessão ativa para parar.")

            elif choice == '0':
                print("\nDesligando simulador...")
                break
            
            else:
                print("\n[!] Opção inválida.")
                
        except KeyboardInterrupt:
            print("\nSaindo...")
            break

if __name__ == "__main__":

    main()