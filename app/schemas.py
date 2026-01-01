from typing import List, Optional
from pydantic import BaseModel

# Church Info
class Pastor(BaseModel):
    name: str
    title: str

class ServiceTime(BaseModel):
    day: str
    time: str
    type: str

class ChurchInfo(BaseModel):
    name: str
    subtitle: str
    mission: str
    vision: str
    founded_year: str
    pastor: Pastor
    address: str
    phone: str
    email: str
    service_times: List[ServiceTime]
    welcome_message: str

# Fellowships
class FellowshipGroup(BaseModel):
    name: str
    english_name: str
    age_range: str
    meeting_time: str
    description: str
    image: str
    contact: str

class Fellowships(BaseModel):
    groups: List[FellowshipGroup]
    intro: str

# History
class TimelineItem(BaseModel):
    year: str
    title: str
    description: str
    icon: str

class Founder(BaseModel):
    name: str
    description: str

class History(BaseModel):
    timeline: List[TimelineItem]
    founder: Founder
    milestone_text: str

# Ministries & Events
class Ministry(BaseModel):
    name: str
    description: str
    opportunities: List[str]
    schedule: str
    contact: str

class Event(BaseModel):
    name: str
    date: str
    description: str

class Ministries(BaseModel):
    ministries: List[Ministry]
    events: List[Event]

# Sermons
class Sermon(BaseModel):
    title: str
    preacher: str
    date: str
    scripture: str
    description: str
    audio_url: Optional[str] = None
    video_url: Optional[str] = None
    thumbnail: Optional[str] = None

class SermonSeries(BaseModel):
    title: str
    description: str
    sermons: List[Sermon]

class Sermons(BaseModel):
    series: List[SermonSeries]
    latest_sermons: List[Sermon]
