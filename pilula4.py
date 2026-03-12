import statistics as st
#Entrada
lote1 = int(input('produção lote 1: '))
lote2 = int(input('produção lote 2:'))
lote3 = int(input('produção lote 3: '))
#processamentos
media = st.mean( (lote1,lote2,lote3) )
desvio = st.stdev( (lote1,lote2,lote3))
#saida
print(f'media: {media:.2f}')
print(f'devio padrão; {desvio: .2f}')