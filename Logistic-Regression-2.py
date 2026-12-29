from sklearn.linear_model import LogisticRegression


x = [[0], [1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13], [14]]


y = [0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1]

model = LogisticRegression()

model.fit(x, y)

m = model.coef_[0][0]
c = model.intercept_[0]

print("Slope:", m)
print("Intercept:", c)


new_emails = [[2], [10]]

predictions = model.predict(new_emails)
probabilities = model.predict_proba(new_emails)

for email, pred, prob in zip(new_emails, predictions, probabilities):
    result = "Spam" if pred == 1 else "Not Spam"
    print(f"Suspicious words: {email[0]} -> {result} (spam probability: {prob[1]:.2f})")