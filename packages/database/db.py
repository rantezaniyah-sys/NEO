class Database:
  def __init__(self, **columns):
    self.columns = columns
    self.data = []
    pass
  def insert_column(self, column):
    self.columns[column] = None
    pass
  def insert_data(self, column, data):
    if column not in self.columns:
      raise ValueError(f"Unknown column: {column}")
    self.data.append({column: data})
    pass
  def delete_data(self, column, data):
    if column not in self.columns:
      raise ValueError(f"Unknown column: {column}")
    self.data = [
            row for row in self.data
            if row.get(column) != data
        ]
  pass
