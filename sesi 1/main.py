import random

nama_user = input("Masukkan nama kamu : ")
cuypay_posisition = random.randint(1, 4)

bentuk_goa = "|_|"
goa_kosong = [bentuk_goa] * 4
goa = goa_kosong.copy()
goa[cuypay_posisition - 1] = "|O_O|" 
goa_kosong = ' '.join(goa_kosong)
goa = ' '.join(goa)

    
print(f'''Halo {nama_user} perhatikan Goa dibawah ini
      {goa_kosong}
      ''')
Jawaban = int(input("di goa mana Cuypay berada? [1/2/3/4] : "))

Konfirmasi = input(f'apakah kamu yakin dengan jawaban {Jawaban} [y/n]')

if Konfirmasi == "n" :
    print("Program dihentikan!")
    exit()
elif Konfirmasi == "y" :
    if cuypay_posisition == Jawaban :
        print(f'{goa} \nSelamat {nama_user} kamu menang, posisi Cuypy ada di {cuypay_posisition} ')
    else :
        print(f'{goa} \nKamu kalah, posisi Cuypy ada di {cuypay_posisition} ')
else :
    print(NameError)