from time import sleep

print("======ALARME=======")

horas= int(input("Digite quantas horas deseja contar: "))
min= int(input("Digite quantos minutos deseja contar: "))
seg= int(input("Digite quantos segundos deseja contar: "))
total= (horas*3600)+(min*60)+seg
while total>0:
    h= total//3600
    m= (total%3600)//60
    s= total%60
    print(f"{h:02d} horas : {m:02d} minutos : {s:02d} segundos",
     end="\r")
    sleep(1)
    total -=1