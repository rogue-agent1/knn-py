#!/usr/bin/env python3
"""K-Nearest Neighbors classifier."""
import math,argparse,json,collections
def dist(a,b): return math.sqrt(sum((x-y)**2 for x,y in zip(a,b)))
def knn(X_train,y_train,x,k=3):
    dists=[(dist(x,X_train[i]),y_train[i]) for i in range(len(X_train))]
    dists.sort();neighbors=[label for _,label in dists[:k]]
    return collections.Counter(neighbors).most_common(1)[0][0]
def main():
    p=argparse.ArgumentParser();p.add_argument("file");p.add_argument("-k",type=int,default=3)
    a=p.parse_args();data=json.load(open(a.file));X=data["X"];y=data["y"]
    correct=0
    for i in range(len(X)):
        X_train=X[:i]+X[i+1:];y_train=y[:i]+y[i+1:]
        pred=knn(X_train,y_train,X[i],a.k)
        if pred==y[i]: correct+=1
    print(f"LOO Accuracy: {correct/len(X):.2%}")
if __name__=="__main__": main()
