class ProductOfNumbers {
    vector<int> numbers;
public:
    ProductOfNumbers() {
        
    }
    void add(int num) {
        numbers.push_back(num);
    }
    int getProduct(int k) {
        int size = numbers.size();
        int product = 1;
        for (int i=size-k; i < size; i++) {
            product *= numbers[i];
        }
        return product;
    }
};

/**
 * Your ProductOfNumbers object will be instantiated and called as such:
 * ProductOfNumbers* obj = new ProductOfNumbers();
 * obj->add(num);
 * int param_2 = obj->getProduct(k);
 */