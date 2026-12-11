#include <iostream>
#include <fstream>

int processDay1Part1(const char* filename) {
    std::ifstream input(filename);
    int previousDepth = 0;
    if(!(input >> previousDepth)) return 0;
    int currentDepth = 0;
    int counter = 0;
    while(input >> currentDepth) {
        if(currentDepth > previousDepth) counter++;
        previousDepth = currentDepth;
    }
    input.close();
    return counter;
}

int processDay1Part2(const char* filename) {
    std::ifstream input(filename);
    int a = 0, b = 0, c = 0, d = 0;
    if(!(input >> a >> b >> c)) return 0;
    int counter = 0;
    while(input >> d) {
        if((a + b + c) < (b + c + d)) counter++;
        a = b;
        b = c;
        c = d;
    }
    input.close();
    return counter;
}

int main(int argc, char** argv) {
    if(argc == 1) {std::cout<<"Merci d'indiquer le nom du fichier de test"<<std::endl; return 1;}
    std::cout<<processDay1Part1(argv[1])<<'\n';
    std::cout<<processDay1Part2(argv[1]);
    return 0;
}