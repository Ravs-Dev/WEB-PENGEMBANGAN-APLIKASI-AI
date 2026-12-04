import unittest
from app.auth import get_announcements, get_campus_stats, init_db, login_user, verify_session_token
from app.gemini_client import build_system_prompt, get_tool_declarations
from app.knowledge import (
    tool_get_academic_calendar,
    tool_get_academic_guide,
    tool_get_beasiswa_ukm,
    tool_get_campus_contacts,
    tool_get_library_info,
    tool_get_pmb_info,
    tool_get_prodi_info,
    tool_get_surat_legalisir_sop,
)

class SmokeTests(unittest.TestCase):
    def test_campus_tools(self):
        self.assertTrue(tool_get_prodi_info("Ilmu Komputer")["success"])
        self.assertTrue(tool_get_pmb_info()["success"])
        self.assertTrue(tool_get_academic_guide("opensimka")["success"])
        self.assertTrue(tool_get_academic_calendar()["success"])
        self.assertTrue(tool_get_beasiswa_ukm()["success"])
        self.assertTrue(tool_get_library_info()["success"])
        self.assertTrue(tool_get_surat_legalisir_sop()["success"])
        self.assertTrue(tool_get_campus_contacts()["success"])

    def test_auth_and_roles(self):
        init_db()
        res_mhs = login_user("mahasiswa@bbg.ac.id", "mhs123")
        self.assertTrue(res_mhs["success"])
        self.assertEqual(res_mhs["user"]["role"], "mahasiswa")
        self.assertIsNotNone(verify_session_token(res_mhs["token"]))

        res_adm = login_user("admin@bbg.ac.id", "admin123")
        self.assertTrue(res_adm["success"])
        self.assertEqual(res_adm["user"]["role"], "admin")

        mhs_tools = [t["name"] for t in get_tool_declarations("mahasiswa")]
        adm_tools = [t["name"] for t in get_tool_declarations("admin")]
        self.assertNotIn("get_campus_stats", mhs_tools)
        self.assertIn("get_campus_stats", adm_tools)
        self.assertIn("Mahasiswa Aktif", build_system_prompt(res_mhs["user"]))
        self.assertIn("Admin/BAA", build_system_prompt(res_adm["user"]))
        self.assertTrue(len(get_announcements()) >= 1)
        self.assertIn("total_users", get_campus_stats())

if __name__ == "__main__":
    unittest.main()
