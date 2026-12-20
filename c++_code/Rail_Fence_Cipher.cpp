
#include <iostream>
#include <vector>
using namespace std;

string encryptText(string text, int key) {
    vector<string> res(key, "");
    int row = 0;
    bool down = true;

    for (char ch : text) {
        res[row] += ch;

        if (row == 0)
            down = true;
        else if (row == key - 1)
            down = false;

        if (down)
            row++;
        else
            row--;
    }

    string result = "";

    for (int i = 0; i < key; i++) {
        result += res[i];
    }

    return result;
}


string decryptText(string text, int key) {
    int n = text.length();

    vector<vector<char>> res(key, vector<char>(n, ' '));

    int row = 0;
    bool down = true;

    // Mark zigzag positions
    for (int col = 0; col < n; col++) {
        res[row][col] = '*';

        if (row == 0)
            down = true;
        else if (row == key - 1)
            down = false;

        if (down)
            row++;
        else
            row--;
    }

    // Fill characters row-wise
    int index = 0;

    for (int i = 0; i < key; i++) {
        for (int j = 0; j < n; j++) {
            if (res[i][j] == '*') {
                res[i][j] = text[index];
                index++;
            }
        }
    }

    // Read zigzag
    string result = "";
    row = 0;
    down = true;

    for (int col = 0; col < n; col++) {
        result += res[row][col];

        if (row == 0)
            down = true;
        else if (row == key - 1)
            down = false;

        if (down)
            row++;
        else
            row--;
    }

    return result;
}


int main() {
    string plain_text;
    int key;

    cout << "Enter the text: ";
    getline(cin, plain_text);

    cout << "Enter the key: ";
    cin >> key;

    string encrypted = encryptText(plain_text, key);
    cout << "Encrypted: " << encrypted << endl;

    string decrypted = decryptText(encrypted, key);
    cout << "Decrypted: " << decrypted << endl;

    return 0;
}

/*
Important: This code assumes key >= 2 and key <= text.length(). For a 
key of 1, encryption and decryption should simply return the original 
text.
*/