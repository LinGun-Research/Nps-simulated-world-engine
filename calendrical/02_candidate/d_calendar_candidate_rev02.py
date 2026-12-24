"""Isolated D lane candidate; no historical module imports or deployment entry.

Scope: stated legacy arithmetic, civil/astronomical-policy separation and two
named local transcriptions. Neither an ephemeris nor a full autonomous calendar.
References: original qixing.py L31/94; geo.py L27-39/49-60;
calendrics.py L18-25/50-69/130-181/191-207/272-337; 03_reference freeze.
"""
from datetime import date, datetime, timedelta, timezone
from fractions import Fraction
from math import isfinite
import re

_STEMS = "甲乙丙丁戊己庚辛壬癸"
_BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
_J2000 = 2451545
_UTC8 = timezone(timedelta(hours=8))
_TZ_UTC = timezone.utc

# The four position parameters are ordered: term, angle, branch, civil month.
_JIE = (
    ("立春", 315, "寅", 2), ("惊蛰", 345, "卯", 3),
    ("清明", 15, "辰", 4), ("立夏", 45, "巳", 5),
    ("芒种", 75, "午", 6), ("小暑", 105, "未", 7),
    ("立秋", 135, "申", 8), ("白露", 165, "酉", 9),
    ("寒露", 195, "戌", 10), ("立冬", 225, "亥", 11),
    ("大雪", 255, "子", 12), ("小寒", 285, "丑", 1),
)
_BY_JIE = {term[0]: (i, *term[1:]) for i, term in enumerate(_JIE)}
_NAYIN_ZAO_MING = (
    "海中金", "爐中火", "大林木", "路傍土", "劍鋒金", "山頭火",
    "澗下水", "城頭土", "白蠟金", "楊柳木", "泉中水", "屋上土",
    "霹靂火", "松柏木", "長流水", "沙中金", "山下火", "平地木",
    "壁上土", "金箔金", "覆燈火", "天河水", "大驛土", "釵釧金",
    "桑柘木", "大溪水", "沙中土", "天上火", "石榴木", "大海水",
)
_NAYIN_MING_LI = (
    "海中金", "炉中火", "大林木", "路旁土", "剑锋金", "山头火",
    "涧下水", "城头土", "白腊金", "杨柳木", "泉中水", "屋上土",
    "霹雳火", "松柏木", "长流水", "沙中金", "山下火", "平地木",
    "壁上土", "金箔金", "覆灯火", "天河水", "大驿土", "钗钏金",
    "桑柘木", "大溪水", "沙中土", "天上火", "石榴木", "大海水",
)
_NAYIN = {"ZAO_MING_L4647": _NAYIN_ZAO_MING, "MING_LI_L65_183": _NAYIN_MING_LI}

def _finite(value, field):
    if type(value) not in (int, float):
        raise ValueError(f"{field} must be a finite number")
    try:
        v = float(value)
    except OverflowError as exc:
        raise ValueError(f"{field} outside numeric domain") from exc
    if not isfinite(v):
        raise ValueError(f"{field} must be a finite number")
    return v

def _aware(text):
    shape = r"[0-9]{4}-[0-9]{2}-[0-9]{2}T(?:[01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9](?:\.[0-9]{1,6})?(?:Z|[+-][0-9]{2}:[0-5][0-9])"
    if type(text) is not str or not re.fullmatch(shape, text):
        raise ValueError("expected ISO YYYY-MM-DDTHH:MM:SS with ordinary clock and explicit offset")
    stamp = datetime.fromisoformat(text)
    if stamp.utcoffset() is None:
        raise ValueError("an explicit UTC offset is required")
    if not 1900 <= stamp.astimezone(_UTC8).year <= 2100:
        raise ValueError("candidate scope: UTC+08 civil years 1900–2100 only")
    return stamp

def _date(year, month, day):
    if any(type(x) is not int for x in (year, month, day)):
        raise ValueError("year, month and day must be integers")
    return date(year, month, day)

def gregorian_jdn(year, month, day):
    """Midday JDN of a valid proleptic Gregorian date, not a historical reform."""
    return _date(year, month, day).toordinal() + 1721425

def lunar_mean_longitude(jd, *, model):
    """Legacy affine mean angle only, in degrees; no centre/frame accuracy claim."""
    if model != "LEGACY_AFFINE_J2000_DAY":
        raise ValueError("no true/apparent, site, or precision ephemeris model supplied")
    day = _finite(jd, "JD")
    if not 2_000_000 <= day <= 3_000_000:
        raise ValueError("legacy affine day argument outside bounded numeric domain")
    return (218.32 + 13.176 * (day - _J2000)) % 360.0

def mean_subsolar_longitude(ut_hour):
    """East-positive meridian of mean local noon, UT1 template, no equation of time."""
    h = _finite(ut_hour, "UT1 hour")
    if not 0 <= h < 24:
        raise ValueError("UT1 hour outside [0,24)")
    e = (180.0 - 15.0 * h) % 360.0
    return e if e <= 180.0 else e - 360.0

def qiheng_diameter_li(level):
    """Exact traditional model diameter in li. Not physical Earth dimensions."""
    if type(level) is not int or not 1 <= level <= 7:
        raise ValueError("seven-heng number must be an integer 1..7")
    return Fraction(238000) + (level - 1) * Fraction(119000, 3)

def ganzhi_at(index):
    if type(index) is not int or not 0 <= index < 60:
        raise ValueError("absolute sexagenary index outside integer 0..59")
    return _STEMS[index % 10] + _BRANCHES[index % 12]

def ganzhi_index(pair):
    if type(pair) is not str or len(pair) != 2:
        raise ValueError("expected a two-character stem-branch pair")
    for i in range(60):
        if ganzhi_at(i) == pair:
            return i
    raise ValueError("invalid stem-branch pair")

def advance_ganzhi(index, steps):
    ganzhi_at(index)
    if type(steps) is not int:
        raise ValueError("explicit cyclic step must be an integer")
    return (index + steps) % 60

def nayin_at(index, *, edition):
    pair = ganzhi_at(index)
    if type(edition) is not str or edition not in _NAYIN:
        raise ValueError("named Na Yin source edition required")
    title = _NAYIN[edition][index // 2]
    return (pair, title, title[-1])

def jie_table_axes():
    return tuple((angle, term, branch) for term, angle, branch, _ in _JIE)

def select_jie(instant, rows):
    """Apply a provenance-checked supplied contiguous jie table. Never solve or guess."""
    at = _aware(instant).astimezone(_UTC8)
    if not isinstance(rows, (list, tuple)) or len(rows) < 2:
        raise ValueError("at least two ordered jie records required")
    selected = None
    prior = None
    for row in rows:
        if not isinstance(row, (list, tuple)) or len(row) != 2:
            raise ValueError("each jie record requires name and instant")
        name, text = row
        if type(name) is not str or name not in _BY_JIE:
            raise ValueError("not one of 12 named preceding jie")
        order, angle, branch, month = _BY_JIE[name]
        moment = _aware(text).astimezone(_UTC8)
        if moment.month != month:
            raise ValueError("jie outside its UTC+08 civil month in this profile")
        if prior is not None:
            p_order, p_angle, p_branch, p_name, p_moment = prior
            spacing = moment - p_moment
            if order != (p_order + 1) % 12 or not timedelta(days=20) <= spacing <= timedelta(days=40):
                raise ValueError("missing, duplicate, or out-of-order jie")
            if p_moment <= at < moment:
                solar_year = p_moment.year - (p_name == "小寒")
                selected = p_name, p_angle, p_branch, solar_year, p_order
        prior = (order, angle, branch, name, moment)
    if selected is None:
        raise ValueError("instant outside bracketed jie coverage")
    return selected

def solar_clock(instant, longitude_east_deg, eot_minutes):
    """Shift a UTC+08 civil timestamp by longitude and supplied signed EoT minutes.

    Retains whole-day offset and wall-clock time; returns a *naive* wall clock
    (not an absolute instant) as a different type than the UTC+08 instant.
    EoT is a caller-frozen input. Supplying 0 selects mean-solar geometry only.
    """
    civil = _aware(instant).astimezone(_UTC8)
    lon = _finite(longitude_east_deg, "east longitude in degrees")
    eot = _finite(eot_minutes, "equation of time in minutes")
    if not -180.0 <= lon <= 180.0 or not -60 <= eot <= 60:
        raise ValueError("longitude or supplied equation of time outside profile")
    shifted = civil.replace(tzinfo=None) + timedelta(minutes=4*(lon-120.0)+eot)
    offset = (shifted.date() - civil.date()).days
    return offset, shifted

def pillars(instant, rows, *, policy, longitude_east_deg=None, eot_minutes=None):
    """Only named legacy 00:00 day rollover with 23:00 Rat hour of that day.

    Year and month use civil instant plus independently supplied jie. Day
    and hour use civil clock, or the named longitude clock if explicitly requested.
    """
    if policy != "UTC8_JIE_00_DAY_23_RAT_SAME_DAY":
        raise ValueError("unsupported or unspecified year/day boundary policy")
    if (longitude_east_deg is None) != (eot_minutes is None):
        raise ValueError("provide both longitude and EoT or neither")
    term, angle, branch, year, month_idx = select_jie(instant, rows)
    year_index = (year - 1984) % 60
    year_name = ganzhi_at(year_index)
    year_stem_index = _STEMS.index(year_name[0])
    month_name = _STEMS[(2 * year_stem_index + 2 + month_idx) % 10] + branch
    local = _aware(instant).astimezone(_UTC8)
    wall = local.replace(tzinfo=None)
    if longitude_east_deg is not None:
        _, wall = solar_clock(instant, longitude_east_deg, eot_minutes)
    day_index = (wall.date() - date(2000, 1, 7)).days % 60
    day_name = ganzhi_at(day_index)
    hour_branch = ((wall.hour + 1) // 2) % 12
    child_stem = 2 * (_STEMS.index(day_name[0]) % 5)
    hour_name = _STEMS[(child_stem + hour_branch) % 10] + _BRANCHES[hour_branch]
    return year_name, month_name, day_name, hour_name
