
import logging
from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, String, JSON, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

Base = declarative_base()

class AnalysisResult(Base):
    __tablename__ = "analysis_results"
    id = Column(Integer, primary_key=True)
    document_name = Column(String)
    result = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)

engine = create_engine("sqlite:///analysis.db")
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)

def save_analysis_result(document_name, result):
    session = Session()
    record = AnalysisResult(
        document_name=document_name,
        result=result
    )
    session.add(record)
    session.commit()
    session.close()
    logger.info("Analysis result saved successfully.")
