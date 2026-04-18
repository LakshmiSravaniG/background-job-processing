import time
from .database import SessionLocal
from .crud import update_job_status


def process_job(job_id: int):
    db = SessionLocal()

    # Step 1: Mark as in_progress
    update_job_status(db, job_id, "in_progress")

    # Step 2: Simulate delay
    time.sleep(7)

    # Step 3: Complete job
    result = f"Job {job_id} completed successfully"
    update_job_status(db, job_id, "completed", result)

    db.close()
