from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.linear_model import LogisticRegression

MODELS = {
    "NB": MultinomialNB(),
    "SVM": LinearSVC(),
    "LR": LogisticRegression(max_iter=500)
}