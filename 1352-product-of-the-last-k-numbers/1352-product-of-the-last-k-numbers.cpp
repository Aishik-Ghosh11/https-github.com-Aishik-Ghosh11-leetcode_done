class ProductOfNumbers {
private:
    std::vector<int> prefix{1};
public:
    ProductOfNumbers() {
        prefix.reserve(4*1e4);
        prefix.push_back(1);
    }
    void add(int num) {
        if(num > 0) {
            prefix.push_back(prefix.back() * num);
        } else {
            prefix = {1};
        }
    }
    int getProduct(int k) {
        if(k >= prefix.size()) return 0;
        return prefix.back() / prefix[prefix.size()-k-1];
    }
};

/**
 * Your ProductOfNumbers object will be instantiated and called as such:
 * ProductOfNumbers* obj = new ProductOfNumbers();
 * obj->add(num);
 * int param_2 = obj->getProduct(k);
 */