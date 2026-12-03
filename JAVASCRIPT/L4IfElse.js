// var angka = 2;
// if (angka % 2 == 0) {
//   alert(angka + " adalah bilangan genap");
// } else {
//   alert(angka + " adalah bilangan ganjil");
// }

var jmlAngkot =10;
var angkotBeroperasi = 6;

for(var noAngkot = 1; noAngkot <= jmlAngkot; noAngkot++) {

    if(noAngkot <= 6) {
        console.log('Angkot no. ' + noAngkot + ' beroperasi dengan baik.');
    } else {
        console.log('Angkot no. ' + noAngkot + ' sedang tidak beroperasi.')
    }
}