from datetime import datetime, timezone
from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.errors import BadRequest
from app.schemas import ErrorResponse
from app.schemas.candidate import Candidate, CandidateAnalysis, CandidateList
from app.services.data_source import DataSource, get_data_source

router = APIRouter(tags=["candidates"], responses={400: {"model": ErrorResponse}, 501: {"model": ErrorResponse}})


@router.get("/candidates", response_model=CandidateList)
def list_candidates(
    ra: Annotated[float, Query(ge=0, lt=360, description="Right ascension, degrees (ICRS)")],
    dec: Annotated[float, Query(ge=-90, le=90, description="Declination, degrees")],
    radius: Annotated[float, Query(gt=0, le=5, description="Search radius, degrees. Real data: at most 0.25 (one 1800\" cutout per frame)")] = 0.25,
    band: Annotated[str | None, Query(pattern="^D[1-6]$", description="SPHEREx band to analyze")]=None,
    pipeline: Annotated[str | None, Query(pattern="^v\\d+$", description="Processing pipeline, e.g. v27")]=None,
    start: Annotated[datetime | None, Query(description="Only frames at/after this UTC time (ISO-8601)")] = None,
    end: Annotated[datetime | None, Query(description="Only frames at/before this UTC time (ISO-8601)")] = None,
    ds: DataSource = Depends(get_data_source),
) -> CandidateList:
    """Candidates from mock fixtures or the real FITS detection engine.
    start/end restrict the frames to a time window, like /api/search (needed for moving objects)."""
    def utc(t: datetime | None) -> datetime | None:
        return t.replace(tzinfo=timezone.utc) if t is not None and t.tzinfo is None else t
    start, end = utc(start), utc(end)
    if start and end and end < start:
        raise BadRequest("end must be after start")
    found = ds.candidates(ra, dec, radius, band=band, pipeline=pipeline, start=start, end=end)
    return CandidateList(query={"ra": ra, "dec": dec, "radius": radius, "band": band, "pipeline": pipeline,
                                "start": start.isoformat() if start else None,
                                "end": end.isoformat() if end else None}, candidates=found, count=len(found),
                         analysis=CandidateAnalysis(state="completed", data_source=ds.name))


@router.get("/candidates/{candidate_id}", response_model=Candidate, responses={404: {"model": ErrorResponse}})
def get_candidate(candidate_id: str, ds: DataSource = Depends(get_data_source)) -> Candidate:
    return ds.get_candidate(candidate_id)
