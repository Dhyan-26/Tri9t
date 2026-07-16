from sqlalchemy.orm import Session

from app.models.db_node import DBNode


def get_version_map(db: Session, version_id: int):
    """
    Returns:
    {
        section_number: content_hash
    }
    """

    nodes = (
        db.query(DBNode)
        .filter(DBNode.version_id == version_id)
        .all()
    )

    version_map = {}

    for node in nodes:
        version_map[node.section_number] = node.content_hash

    return version_map
def compare_versions(old_map, new_map):

    result = {
        "added": [],
        "modified": [],
        "deleted": [],
        "unchanged": []
    }

    for section in new_map:

        if section not in old_map:
            result["added"].append(section)
                        
        elif new_map[section] != old_map[section]:
            result["modified"].append(section)

        else:
            result["unchanged"].append(section)
            
        
    for section in old_map:

        if section not in new_map:
            result["deleted"].append(section)
    
    return result

def compare_document_versions(db, old_version, new_version):
    old_map = get_version_map(db, old_version)
    new_map = get_version_map(db, new_version)
    return compare_versions(old_map, new_map)