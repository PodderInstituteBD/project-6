class palyer:
    def __init__(self,name,goal,award):
        self.name=name
        self.goal=goal
        self.award=award


    def __len__(self):
        return (self.goal)
f=palyer("messi",700,"world cup")

print(len(f))
