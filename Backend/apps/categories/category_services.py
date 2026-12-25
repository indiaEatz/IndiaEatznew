
from models import db


# GET: Fetch all categories
def get_all_categories():

    query = """
        SELECT id, name, description, image
        FROM categories
    """

    result = db.session.execute(db.text(query))

    categories = []

    for row in result:
        categories.append({
            "id": row.id,
            "name": row.name,
            "description": row.description,
            "image": row.image
        })

    return categories


# GET: Fetch category by ID
def get_category_by_id(category_id):

    query = """
        SELECT id, name, description, image
        FROM categories
        WHERE id = :category_id
    """

    result = db.session.execute(
        db.text(query),
        {"category_id": category_id}
    )

    row = result.fetchone()

    if row is None:
        return None

    return {
        "id": row.id,
        "name": row.name,
        "description": row.description,
        "image": row.image
    }


# POST: Create new category
def create_category(data):

    query = """
        INSERT INTO categories (name, description, image)
        VALUES (:name, :description, :image)
    """

    result = db.session.execute(
        db.text(query),
        {
            "name": data.get("name"),
            "description": data.get("description"),
            "image": data.get("image")
        }
    )

    db.session.commit()

    category_id = result.lastrowid

from models import db


# GET: Fetch all categories
def get_all_categories():

    query = """
        SELECT id, name, description, image
        FROM categories
    """

    result = db.session.execute(db.text(query))

    categories = []

    for row in result:
        categories.append({
            "id": row.id,
            "name": row.name,
            "description": row.description,
            "image": row.image
        })

    return categories


# GET: Fetch category by ID
def get_category_by_id(category_id):

    query = """
        SELECT id, name, description, image
        FROM categories
        WHERE id = :category_id
    """

    result = db.session.execute(
        db.text(query),
        {"category_id": category_id}
    )

    row = result.fetchone()

    if row is None:
        return None

    return {
        "id": row.id,
        "name": row.name,
        "description": row.description,
        "image": row.image
    }


# POST: Create new category with duplicate checking
def create_category(data):

    name = data.get("name", "").strip()

    # Check duplicate category
    check_query = """
        SELECT id
        FROM categories
        WHERE LOWER(name) = LOWER(:name)
    """

    existing = db.session.execute(
        db.text(check_query),
        {"name": name}
    ).fetchone()

    if existing:
        return {
            "success": False,
            "message": "Category already exists"
        }

    # Insert new category
    insert_query = """
        INSERT INTO categories (name, description, image)
        VALUES (:name, :description, :image)
    """

    result = db.session.execute(
        db.text(insert_query),
        {
            "name": name,
            "description": data.get("description"),
            "image": data.get("image")
        }
    )

    db.session.commit()

    return {
        "success": True,
        "id": result.lastrowid,
        "name": name,
        "description": data.get("description"),
        "image": data.get("image")
    }

    return {
        "id": category_id,
        "name": data.get("name"),
        "description": data.get("description"),
        "image": data.get("image")
    }
