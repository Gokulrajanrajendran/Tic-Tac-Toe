import torch
from torch import nn

# Sample data
texts = ["good hotel nice stay", "bad room worst service", "excellent food", "dirty bathroom"]
labels = [1, 0, 1, 0]   # 1 = positive, 0 = negative

# Build tiny vocab
vocab = {w:i+1 for i,w in enumerate(set(" ".join(texts).split()))}
def encode(text):
    return [vocab[w] for w in text.split()]

encoded = [encode(t) for t in texts]
max_len = max(len(s) for s in encoded)
X = torch.tensor([s + [0]*(max_len-len(s)) for s in encoded])
y = torch.tensor(labels)

# Model
class LSTMModel(nn.Module):
    def __init__(self, vocab_size, embed=16, hidden=32):
        super().__init__()
        self.emb = nn.Embedding(vocab_size+1, embed)
        self.lstm = nn.LSTM(embed, hidden, batch_first=True)
        self.fc = nn.Linear(hidden, 2)

    def forward(self, x):
        out,_ = self.lstm(self.emb(x))
        return self.fc(out[:,-1,:])

model = LSTMModel(len(vocab))
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

# Train
for epoch in range(20):
    optimizer.zero_grad()
    out = model(X)
    loss = criterion(out, y)
    loss.backward()
    optimizer.step()
    print("Epoch:", epoch+1, "Loss:", float(loss))

# Test
test_text = "good service"
test = torch.tensor([encode(test_text)])
test = torch.nn.functional.pad(test, (0, max_len-len(test[0])), value=0)
pred = model(test).argmax(1).item()
print("Prediction:", "Positive" if pred==1 else "Negative")
