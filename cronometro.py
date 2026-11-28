import time
import sys

def iniciar_cronometro():
    print("=" * 35)
    print("        CRONÔMETRO SIMPLES        ")
    print("=" * 35)
    input("Pressione [Enter] para iniciar o cronômetro...")
    print("\nCronômetro rodando! Pressione [Ctrl + C] para parar.\n")
    
    inicio = time.time()
    
    try:
        while True:
            decorrido = time.time() - inicio
            minutos, segundos = divmod(decorrido, 60)
            horas, minutos = divmod(minutos, 60)
            centissegundos = int((decorrido - int(decorrido)) * 100)
            
            # \r faz o cursor voltar ao início da linha para atualizar o mesmo lugar
            sys.stdout.write(
                f"\r⏱️  {int(horas):02d}:{int(minutos):02d}:{int(segundos):02d}.{centissegundos:02d} "
            )
            sys.stdout.flush()
            time.sleep(0.04)  # Atualiza suavemente
            
    except KeyboardInterrupt:
        decorrido = time.time() - inicio
        minutos, segundos = divmod(decorrido, 60)
        horas, minutos = divmod(minutos, 60)
        centissegundos = int((decorrido - int(decorrido)) * 100)
        
        print("\n\n" + "=" * 35)
        print("        CRONÔMETRO FINALIZADO     ")
        print("=" * 35)
        print(f"Tempo total: {int(horas):02d}:{int(minutos):02d}:{int(segundos):02d}.{centissegundos:02d}")
        print("=" * 35)

if __name__ == "__main__":
    iniciar_cronometro()
