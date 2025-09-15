#include <iostream>
#include <vector>
using namespace std;

vector<int> findAllIndices(const vector<int> &arr, int target)
{
    vector<int> indices;
    for (int i = 0; i < arr.size(); i++)
    {
        if (arr[i] == target)
        {
            indices.push_back(i);
        }
    }
    return indices;
}

int main()
{
    vector<int> arr = {1, 2, 3, 2, 4, 2, 5};
    int target = 2;
    vector<int> indices = findAllIndices(arr, target);

    for (int idx : indices)
    {
        cout << idx << " ";
    }
    // Output: 1 3 5
    return 0;
}
