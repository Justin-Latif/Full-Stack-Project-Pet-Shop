from app import db

class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    # Basic application info
    applicant_name = db.Column(db.String(80), nullable=False)
    applicant_email = db.Column(db.String(120), nullable=False)
    application_date = db.Column(db.DateTime, default=db.func.current_timestamp())
    
    # Status tracking
    status = db.Column(db.String(20), default='pending')  # e.g., pending/approved/rejected
    
    # Relationships
    pet_id = db.Column(db.Integer, db.ForeignKey('pet.id'))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

    def __repr__(self):
        return f'<Application {self.id} by {self.applicant_name}>'