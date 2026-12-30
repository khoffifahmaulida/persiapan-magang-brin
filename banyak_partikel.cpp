#include <iostream>
#include <vector>
using namespace std;

int main () {
     double massa = 0.938; // massa proton (GeV/c^2)
   vector<double> daftar_kecepatan = {0.50, 0.65, 0.80, 0.92, 0.99};
    
     cout << "=== Hasil Analisis 5 Partikel ===" << endl;

     for (int i = 0; i < daftar_kecepatan.size(); i++) {
         double momentum = massa * daftar_kecepatan[i];
         cout << "Partikel ke-" << i+1 << " | Momentum: "<<momentum<<" GeV/c" << endl;
     }

     return 0;
}
