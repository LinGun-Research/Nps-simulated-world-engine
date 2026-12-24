"""Independent fixture checks; loads only the named isolated candidate."""
import hashlib
import importlib.util
import json
import math
import unittest
from pathlib import Path

root = Path(__file__).resolve().parent.parent
candidate = root / "02_candidate/d_calendar_candidate_rev02.py"
reference = root / "03_reference/d_calendar_vectors.json"
assertion_sha = "bbab1974ea445bc5bf598ba8b87e41cf98c9d6c5c923d7fa411da52cf3158c74"
payload = reference.read_bytes()
if hashlib.sha256(payload).hexdigest() != assertion_sha:
    raise SystemExit("frozen reference SHA mismatch")
vectors = json.loads(payload)
spec = importlib.util.spec_from_file_location("nps_d_calendar_isolated", candidate)
if Path(spec.origin).resolve() != candidate or candidate.is_symlink():
    raise SystemExit("unexpected execution source")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
print(f"CANDIDATE={candidate} SHA256={hashlib.sha256(candidate.read_bytes()).hexdigest()}", flush=True)
print(f"REFERENCE={reference} SHA256={assertion_sha}", flush=True)
p4, p5, p6 = (vectors[k] for k in ("wp04","wp05","wp06"))
policy = "UTC8_JIE_00_DAY_23_RAT_SAME_DAY"
moon_model = "LEGACY_AFFINE_J2000_DAY"

class WP04Astronomy(unittest.TestCase):
    def test_lunar_affine_backward_wrap_and_units(self):
        for days, expected in p4["moon_mean_j2000_days_degrees"]:
            with self.subTest(days=days):
                self.assertAlmostEqual(mod.lunar_mean_longitude(2451545+days,model=moon_model),expected,places=8)

    def test_old_lunar_arithmetic_contradiction_not_legacy_run(self):
        old_next = 218.32+13.176/365.25   # H02 L94 only, not loading old code
        self.assertGreater(abs(old_next-231.496),13)

    def test_reject_moon_ephemeris_semantics(self):
        for model in ["GCRS_APPARENT", "TOPOCENTRIC", "", None]:
            with self.subTest(model=model), self.assertRaises(ValueError):
                mod.lunar_mean_longitude(2451545,model=model)
        for invalid in (float('inf'), float('nan'), True, "2451545", 10**500):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                mod.lunar_mean_longitude(invalid,model=moon_model)

    def test_greenwich_phase_and_east_direction(self):
        for h, east in p4["geo_greenwich_mean_UT_hour_longitude_positive_east"]:
            with self.subTest(h=h):
                self.assertEqual(mod.mean_subsolar_longitude(h),east)
        for h in (-1,24,True,float("nan")):
            with self.subTest(h=h), self.assertRaises(ValueError):
                mod.mean_subsolar_longitude(h)

    def test_seven_heng_exact_and_step(self):
        values = []
        for k, (num, den) in enumerate(p4["geo_qiheng_li_rational"],1):
            f = mod.qiheng_diameter_li(k)
            self.assertEqual((f.numerator,f.denominator),(num,den))
            values.append(f)
        self.assertEqual([((b-a).numerator,(b-a).denominator) for a,b in zip(values, values[1:])],[(119000,3)]*6)
        for invalid in (0,8,True,1.0,"2"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                mod.qiheng_diameter_li(invalid)

class WP05TimeAndPillars(unittest.TestCase):
    def test_twelve_boundaries_exclude_zhongqi(self):
        axes=mod.jie_table_axes()
        self.assertEqual(axes,tuple(tuple(x) for x in p5["jie_axes"]))
        self.assertFalse({a[0] for a in axes}&{a[0] for a in p5["zhongqi_negative_tests"]})
        for _, name in p5["zhongqi_negative_tests"]:
            with self.subTest(term=name), self.assertRaises(ValueError):
                mod.select_jie("2000-02-05T00:00:00+08:00", [["立春","2000-02-04T20:40:24+08:00"],[name,"2000-03-20T00:00:00+08:00"]])

    def test_cross_year_and_qingming_synthetic_brackets(self):
        for instant, term, branch, expected_year in p5["synthetic_select"]:
            with self.subTest(instant=instant):
                n, _, z, year, _ = mod.select_jie(instant,p5["synthetic_cross_year_jie"])
                self.assertEqual((n,z,year),(term,branch,expected_year))

    def test_m01_frozen_programme_at_lichun_not_observational_precision(self):
        for instant, *expected in p5["m01_pillars"]:
            with self.subTest(instant=instant):
                self.assertEqual(mod.pillars(instant,p5["m01_jie"],policy=policy),tuple(expected))
        self.assertEqual(mod.pillars("2000-02-04T12:40:24+00:00",p5["m01_jie"],policy=policy),tuple(p5["m01_pillars"][1][1:]))

    def test_named_profiles_no_unwitnessed_fallback(self):
        with self.assertRaises(ValueError):
            mod.pillars("2000-02-04T20:40:24+08:00",p5["m01_jie"],policy="SPRING_FESTIVAL_ZI_ROLLOVER")
        with self.assertRaises(ValueError):
            mod.pillars("2000-02-04T20:40:24+08:00",p5["m01_jie"],policy=policy,longitude_east_deg=0)
        for invalid in [[],p5["m01_jie"][::2],p5["m01_jie"][::-1],p5["m01_jie"][:2]+p5["m01_jie"][:1]]:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                mod.select_jie("2000-02-04T20:40:24+08:00",invalid)
        for invalid in ("2000-02-04T20:40:24","1900-02-29T20:40:24+08:00","2000-02-04T24:00:00+08:00","2000-04-03T00:00:00+08:00",None):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                mod.select_jie(invalid,p5["m01_jie"])

    def test_solar_shift_cross_year_and_leap_day(self):
        for instant, lon, eot, days, clock in p5["solar_clock"]:
            with self.subTest(instant=instant,lon=lon,eot=eot):
                d, wall = mod.solar_clock(instant,lon,eot)
                self.assertEqual((d,wall.isoformat(),wall.tzinfo),(days,clock,None))
        for lon, eot in ((True,0),(181,0),(0,float("nan")),(0,None)):
            with self.subTest(lon=lon,eot=eot), self.assertRaises(ValueError):
                mod.solar_clock("2000-01-01T00:00:00+08:00",lon,eot)

    def test_gregorian_and_clock_control(self):
        self.assertEqual(mod.gregorian_jdn(2000,1,1),2451545)
        self.assertEqual(mod.gregorian_jdn(2000,1,7),2451551)
        for y,m,d in ((1900,2,29),(2000,2,30),(2000,0,1),(2000,1,True)):
            with self.subTest(ymd=(y,m,d)), self.assertRaises(ValueError):
                mod.gregorian_jdn(y,m,d)
        table=p5["synthetic_cross_year_jie"]
        self.assertEqual(mod.pillars("2000-01-07T23:00:00+08:00",table,policy=policy)[2:],("甲子","甲子"))
        self.assertEqual(mod.pillars("2000-01-08T00:00:00+08:00",table,policy=policy)[2:],("乙丑","丙子"))
        self.assertEqual(mod.pillars("2000-01-07T00:00:00+08:00",table,policy=policy,longitude_east_deg=90,eot_minutes=0)[2:],("癸亥","癸亥"))

class WP06NaYin(unittest.TestCase):
    def test_sixty_rows_and_both_absolute_edition_names(self):
        self.assertEqual(len(p6["rows"]),60)
        for index, ganzhi, zao, _, _, ming, element, _ in p6["rows"]:
            with self.subTest(index=index):
                self.assertEqual(mod.ganzhi_at(index),ganzhi)
                self.assertEqual(mod.ganzhi_index(ganzhi),index)
                self.assertEqual(mod.nayin_at(index,edition="ZAO_MING_L4647"),(ganzhi,zao,element))
                self.assertEqual(mod.nayin_at(index,edition="MING_LI_L65_183"),(ganzhi,ming,element))

    def test_30_pairs_and_endpoints(self):
        for ed in ("ZAO_MING_L4647","MING_LI_L65_183"):
            for j in range(0,60,2):
                with self.subTest(ed=ed,j=j):
                    self.assertEqual(mod.nayin_at(j,edition=ed)[1:],mod.nayin_at(j+1,edition=ed)[1:])
        for index, delta, new in p6["cyclic_shifts"]:
            self.assertEqual(mod.advance_ganzhi(index,delta),new)
        self.assertNotEqual(mod.nayin_at(16,edition="ZAO_MING_L4647")[1],mod.nayin_at(16,edition="MING_LI_L65_183")[1])

    def test_illegal_absolute_index_and_edition(self):
        for invalid in p6["negatives"]:
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    mod.ganzhi_at(invalid)
                with self.assertRaises(ValueError):
                    mod.nayin_at(invalid,edition="ZAO_MING_L4647")
        for bad in ("甲丑","癸子","",None):
            with self.assertRaises(ValueError):
                mod.ganzhi_index(bad)
        with self.assertRaises(ValueError):
            mod.nayin_at(0,edition=None)

if __name__=="__main__":
    unittest.main(verbosity=2)
