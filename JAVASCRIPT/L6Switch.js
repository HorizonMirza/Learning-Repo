// var angka = prompt("Masukan angka: ");

// switch (angka) {
//   case "1":
//     alert("anda memasukan angka 1");
//     break;
//   case "2":
//     alert("anda memasukan angka 2");
//     break;
//   case "3":
//     alert("anda memasukan angka 3");
//     break;
//   default :
//     alert("angka yang anda masukan salah.");
//     break;
// }

var item = prompt("Masukan nama/minuman");

switch (item) {
  case "nasi":
  case "daging":
  case "susu":
    alert("makanan / minuman sehat");
    break;
  case "hamburger":
  case "softdrink":
    alert("makanan / minuman tidak sehat");
    break;
default :
alert('anda memasukan nama makanan/minuman yang salah')
break;
}
