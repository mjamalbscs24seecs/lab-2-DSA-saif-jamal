#include <iostream>
#include <string>
using namespace std;

int find(string str, string search)
{
    int tlen = str.size();
    int slen = search.size();
    int totaloccurance = 0;

    for (int i = 0; i <= tlen - slen; i++)
    {
        int j;
        for (j = 0; j < slen; j++)
        {
            if (str[i + j] != search[j])
            {
                break;
            }
        }
        if (j == slen)
        {
            totaloccurance++;
        }
    }

    return totaloccurance;
}

int main()
{
    string str, search;
    cout << "Enter the String: ";
    getline(cin, str);

    cout << "Enter the pattren to search: ";
    getline(cin, search);

    int result = find(str, search);

    cout << "Total occurrence: " << result  << endl;
    if (result == -1)
    {
        cout << "empty pattern. please provide a valid pattern next time.\n";
    }
    else if (result == 0)
    {
        cout << "the pattern \"" << search << "\" was not found in the given text.\n";
    }
    else
    {
        cout << "the pattern \"" << search << "\" appeared " << result << (result == 1 ? " time" : " times") << " in the text.\n";

        if (str.find(search) == 0)
        {
            cout << "interesting! the pattern appears right at the beginning of the text.\n";
        }

        if (str.rfind(search) == str.length() - search.length())
        {
            cout << "also, the pattern is found at the end of the text.\n";
        }
    }
    return 0;
}
