from app import db

class Pet(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    # Pet details
    name = db.Column(db.String(80), nullable=False)
    species = db.Column(db.String(50), nullable=False)  # e.g., dog/cat/bird
    breed = db.Column(db.String(50))
    age = db.Column(db.Integer)
    
    # Adoption info
    is_adopted = db.Column(db.Boolean, default=False)
    adoption_date = db.Column(db.DateTime)
    
    # Relationships
    applications = db.relationship('Application', backref='pet', lazy=True)
    owner_id = db.Column(db.Integer, db.ForeignKey('user.id'))  # After adoption

    def __repr__(self):
        return f'<Pet {self.id}: {self.name} the {self.species}>'