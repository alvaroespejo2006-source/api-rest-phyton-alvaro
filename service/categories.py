from sqlalchemy.orm import Session
from models.category import Category
from schemas.category import CategoryCreate, CategoryUpdate
from fastapi import HTTPException, status


class CategoryService:
    """Agrupa las operaciones CRUD de categorías sobre una sesion de BD."""

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Category).all()

    def get_by_id(self, category_id: int):
        return self.db.query(Category).filter(Category.id == category_id).first()

    def create(self, category_in: CategoryCreate):
        db_category = Category(**category_in.model_dump())
        self.db.add(db_category)
        self.db.commit()
        self.db.refresh(db_category)
        return db_category

    def update(self, category_id: int, category_in: CategoryUpdate):
        db_category = self.get_by_id(category_id)
        if db_category:
            update_data = category_in.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                setattr(db_category, key, value)
            self.db.commit()
            self.db.refresh(db_category)
        return db_category

    def delete(self, category_id: int):
        db_category = self.get_by_id(category_id)
        if db_category:
            self.db.delete(db_category)
            self.db.commit()
            return True
        return False