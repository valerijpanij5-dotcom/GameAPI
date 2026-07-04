
crates = int(input("Кількість ящиків з яблуками: " ))
machine = 0
while crates > 0:
    took = int(input( 'машина забрала' ))
    crates =  crates - took
    machine = machine + 1
print( 'машин підйіхало:', machine )