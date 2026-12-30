#include <iostream>
using namespace std;

int main() {
    double massa = 0.938;    //massa proto dalam GeV/c^2
  double kecepatan = 0.85; //fraksi kecepatan cahaya (v/c)
  double momentum =  massa * kecepatan ;

    cout << "Halo PRFK BRIN!" << endl;
    cout << "Momentum partikel: " << momentum << " GeV/c" << endl;
    return 0;
}
