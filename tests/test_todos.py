"""Ca sai và ca hợp lệ cho bảy quy tắc bắt buộc, độc lập đáp án lô luyện."""
import copy
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import kiem_cabin as qc


class TodoTest(unittest.TestCase):
    def setUp(self):
        self.flags = patch.object(qc, 'FLAGS', [])
        self.flags.start()
        self.addCleanup(self.flags.stop)

    def rules(self):
        return {f['quy_tac'] for f in qc.FLAGS}

    def test_consent_valid_synthetic_and_four_failures(self):
        p = dict(person_id='P1', nguoi_tick='nguoi_tham_gia', trang_thai='hieu_luc',
                 **{k: '1' for k in ('muc_dich', 'du_lieu', 'thoi_han', 'rut_lai', 'lien_he', 'don_vi')})
        row = dict(file='a.mp4', source='real', person_id='P1', consent_id='C1')
        L = {'manifest': [row, dict(row, source='synth', consent_id='')], 'phieu': {'C1': p}}
        qc.todo1_hoso_phieu(L)
        self.assertEqual(qc.FLAGS, [])
        for cid, person, changes, expected in [
            ('', 'P1', {}, 'thieu_phieu'), ('missing', 'P1', {}, 'phieu_khong_ton_tai'),
            ('C1', 'P2', {}, 'phieu_sai_nguoi'), ('C1', 'P1', {'trang_thai': 'da_rut'}, 'phieu_khong_hop_le'),
            ('C1', 'P1', {'don_vi': '0'}, 'phieu_khong_hop_le'),
            ('C1', 'P1', {'nguoi_tick': 'nhan_vien'}, 'phieu_khong_hop_le'),
        ]:
            with self.subTest(expected=expected, changes=changes):
                qc.FLAGS.clear()
                qc.todo1_hoso_phieu({'manifest': [dict(row, consent_id=cid, person_id=person)],
                                    'phieu': {'C1': dict(p, **changes)}})
                self.assertEqual(self.rules(), {expected})

    def test_split_and_coverage_count_only_real(self):
        L = dict(manifest=[dict(file='a', person_id='P', source='real', light='ngay')],
                 nguoi={'P': {'phu_kien': 'kinh'}}, chia_tap={'a': 'train'},
                 muc_tieu={'hang': ['kinh'], 'cot': ['ngay'], 'muc_tieu_moi_o': 1})
        qc.todo2_hoso_chia_tap_ma_tran(L)
        self.assertEqual(qc.FLAGS, [])
        L['manifest'].extend([dict(L['manifest'][0], file='b'),
                              dict(file='s', person_id='', source='synth', light='ngay')])
        L['chia_tap'].update(b='test', s='test')
        L['muc_tieu']['muc_tieu_moi_o'] = 3
        qc.todo2_hoso_chia_tap_ma_tran(L)
        self.assertEqual(self.rules(), {'ro_ri_nguoi', 'synth_trong_test', 'o_thieu'})

    def test_events_boundaries_overlap_invalid_and_missing(self):
        rows = [dict(frame=str(i), eye='closed', mouth='closed', gaze='road', head='front') for i in range(16)]
        event = dict(event='eyes_closed', start='0', end='15')
        L = {'frames': {'c': rows}, 'events': {'c': [event]}}
        qc.todo3_dms_su_kien_vs_frame(L)
        self.assertEqual(qc.FLAGS, [])
        L['events']['c'] = []
        qc.todo3_dms_su_kien_vs_frame(L)
        self.assertEqual(self.rules(), {'frame_thieu_su_kien'})
        qc.FLAGS.clear()
        L['events']['c'] = [event, dict(event, start='8')]
        rows[0].update(eye='open', head='invalid')
        qc.todo3_dms_su_kien_vs_frame(L)
        self.assertEqual(self.rules(), {'su_kien_vs_frame', 'chong_lan', 'gia_tri_khong_hop_le'})

    def test_prompt_ai_five_invalid_and_five_valid_gaze(self):
        cases = [('', 1), ('ROAD', 1), ('Phone', 1), ('unknown', 1), ('road|phone', 1),
                 ('road', 0), ('mirror', 0), ('cluster', 0), ('side', 0), ('phone', 0)]
        counts = []
        for gaze, expected in cases:
            with self.subTest(gaze=gaze):
                qc.FLAGS.clear()
                row = dict(frame='100', eye='open', mouth='closed', head='front', gaze=gaze)
                qc.todo3_dms_su_kien_vs_frame({'frames': {'prompt_test': [row]}, 'events': {}})
                self.assertEqual(len(qc.FLAGS), expected)
                if expected:
                    self.assertEqual(self.rules(), {'gia_tri_khong_hop_le'})
                    self.assertEqual(qc.FLAGS[0]['vi_tri'], '100-100')
                counts.append(len(qc.FLAGS))
        self.assertEqual(sum(counts[:5]), 5)
        self.assertEqual(sum(counts[5:]), 0)

    def test_event_half_coverage_and_gaps(self):
        rows = [dict(frame=str(i), eye='open', mouth='yawn' if i < 15 else 'closed',
                     gaze='road', head='front') for i in range(30)]
        L = {'frames': {'c': rows}, 'events': {'c': [dict(event='yawn', start='0', end='29')]}}
        qc.todo3_dms_su_kien_vs_frame(L)
        self.assertEqual(qc.FLAGS, [])
        rows[14]['mouth'] = 'closed'
        qc.todo3_dms_su_kien_vs_frame(L)
        self.assertEqual(self.rules(), {'su_kien_vs_frame'})
        qc.FLAGS.clear()
        for i, row in enumerate(rows):
            row.update(frame=str(i * 2), eye='closed', mouth='closed')
        L['events']['c'] = []
        qc.todo3_dms_su_kien_vs_frame(L)
        self.assertEqual(qc.FLAGS, [])

    def test_ear_per_clip_per_eye_and_five_frame_boundary(self):
        def points(height):
            return {i: xy for cfg in qc.EAR_DIEM.values() for i, xy in zip(
                [*cfg['khoe'], *cfg['cap'][0], *cfg['cap'][1]],
                [(0, 0), (10, 0), (2, height), (2, 0), (8, height), (8, 0)])}
        L = {'frames': {c: [dict(frame=str(i), eye='open') for i in range(20)] for c in ('glasses', 'normal')}}
        data = {(c, i): points(.5 if c == 'glasses' else (1 if i < 5 else 5))
                for c in L['frames'] for i in range(20)}
        with patch.object(qc, 'diem_dung_duoc', side_effect=lambda lot, c, f: data[c, f]):
            qc.todo4_dms_ear(L)
        self.assertEqual(len(qc.FLAGS), 2)
        self.assertTrue(all(f['doi_tuong'] == 'normal' and f['vi_tri'] == '0-4' for f in qc.FLAGS))

    def test_face_structure_checks_within_group(self):
        points = [dict(group='F1', point_id=str(i), x=str(i), y='0', occluded='0', outside='0') for i in range(50)]
        L = {'frames': {'c': [{'frame': '0'}]}, 'diem': {('c', 0): points}}
        qc.todo5_bai3_cau_truc(L)
        self.assertEqual(qc.FLAGS, [])
        points.extend(dict(p, group='F2') for p in copy.deepcopy(points))
        qc.todo5_bai3_cau_truc(L)
        self.assertEqual(qc.FLAGS, [])
        points.append(dict(points[14]))
        points[0].update(occluded='1', outside='1')
        points[:] = [p for p in points if int(p['point_id']) not in qc.SKELETON['moitrong']]
        for p in points:
            if int(p['point_id']) in qc.SKELETON['mattrai']:
                p['x'] = '100'
        qc.todo5_bai3_cau_truc(L)
        self.assertEqual(self.rules(), {'trung_point_id', 'thieu_skeleton', 'occ_va_out', 'dao_trai_phai'})

    def test_masks_missing_wrist_visibility_and_overlap(self):
        person = dict(id=1, category_id=1, attributes={'seat': 'S1', 'belt': 'fastened'})
        belt = dict(id=2, category_id=4, attributes={'seat': 'S1', 'part': 'diagonal'},
                    segmentation=[[0, 0, 10, 0, 10, 10, 0, 10]])
        L = dict(coco={'images': [{'id': 1, 'width': 20, 'height': 20}]},
                 ten_lop={1: 'person', 4: 'seatbelt'}, anh={1: [person, belt]}, pose={})
        qc.todo6_bai2_mat_na(L)
        self.assertEqual(qc.FLAGS, [])
        L['pose'] = {1: {10: dict(x='5', y='5', occluded='1', outside='0')}}
        qc.todo6_bai2_mat_na(L)
        self.assertEqual(qc.FLAGS, [])
        L['pose'][1][10]['occluded'] = '0'
        L['anh'][1].append(dict(belt, id=3))
        qc.todo6_bai2_mat_na(L)
        self.assertEqual(self.rules(), {'mat_na_phu_tay', 'mat_na_trung'})
        qc.FLAGS.clear()
        L['anh'][1] = [person]
        qc.todo6_bai2_mat_na(L)
        self.assertEqual(self.rules(), {'thieu_mat_na'})

    def test_pose_uncertain_scope_head_and_crossed_wrists(self):
        pose = {i: dict(x=str(20 - i), y='1', occluded='0', outside='0', scope='') for i in range(1, 18)}
        pose[10]['x'], pose[11]['x'] = '0', '30'
        L = dict(ten_lop={1: 'person'}, anh={1: [dict(id=1, category_id=1)]}, pose={1: pose})
        qc.todo7_bai4_pose(L)
        self.assertEqual(qc.FLAGS, [])
        pose[7]['x'] = '99'
        pose[17].update(occluded='1', outside='1')
        qc.todo7_bai4_pose(L)
        self.assertEqual(self.rules(), {'pose_occ_out', 'pose_dao_lr'})
        qc.FLAGS.clear()
        L['pose'][1] = {1: dict(pose[1])}
        qc.todo7_bai4_pose(L)
        self.assertEqual(self.rules(), {'pose_thieu_scope'})
        qc.FLAGS.clear()
        L['pose'][1][1]['scope'] = 'UNCERTAIN_SCOPE'
        qc.todo7_bai4_pose(L)
        self.assertEqual(qc.FLAGS, [])
        L['pose'][1] = {}
        qc.todo7_bai4_pose(L)
        self.assertEqual(self.rules(), {'thieu_pose'})


if __name__ == '__main__':
    unittest.main()
