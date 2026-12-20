#include <iostream>
using namespace std;

string encriptString(string text, int key) {
    string result = "";

    key = (key % 26 + 26) % 26;

    for (auto ch : text) {
        if (ch >= 'A' && ch <= 'Z') {
            result += char((ch - 'A' + key) % 26 + 'A');
        }
        else if (ch >= 'a' && ch <= 'z') {
            result += char((ch - 'a' + key) % 26 + 'a');
        }
        else {
            result += ch;
        }
    }

    return result;
}

string decriptedString(string text, int key) {
    return encriptString(text, -key);
}

int main() {
    string str;

    cout << "Enter the string: ";
    getline(cin, str);

    int key;
    cout << "Enter the key: ";
    cin >> key;

    string desc = encriptString(str, key);

    cout << "The encrypted string: " << desc << endl;

    string original = decriptedString(desc, key);

    cout << "The decrypted string: " << original << endl;

    return 0;
}