class customDataset(Dataset):
  def __init__(self,df):
    self.df=df.drop(columns=['Unnamed: 0'], errors='ignore') # Drop the extra index column

  def __len__(self):
      return self.df.shape[0]

  def __getitem__(self,idx):
      features = self.df.drop(columns=["target"]).iloc[idx].values
      target = self.df['target'].iloc[idx]
      return torch.tensor(features, dtype=torch.float32), torch.tensor(target, dtype=torch.float32)
  

features=13
hidden_size=64
num_layers=4
output_size=1
epochs =500
model = lstm_model(features,hidden_size,num_layers,output_size)
criterion=nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

df=pd.read_csv("/content/my_stock.csv")
dataset=customDataset(df)
loader=DataLoader(dataset,batch_size=64,shuffle=True)

# Original training loop
for i in range(epochs):
  errors=0.0
  model.train()
  for batch_x,batch_y in loader:
    predict=model(batch_x)
    # Ensure batch_y matches predict shape (batch_size, 1) by unsqueezing
    loss=criterion(predict, batch_y.unsqueeze(1))
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    errors=errors+loss.item()
    print(f"traiing error {i} : {errors}")
