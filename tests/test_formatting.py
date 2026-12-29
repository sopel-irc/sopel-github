from __future__ import annotations

import unittest

from sopel_github.formatting import fmt_short_comment_body


class TestShortCommentBody(unittest.TestCase):
    def test_template_before_body(self):
        body = (
            '<!--\r\nPlease fill out this issue template.\r\n-->\r\n'
            '# Summary\r\n> Original message\r\nActual reply'
        )
        self.assertEqual(fmt_short_comment_body(body), 'Actual reply')

    def test_hidden_lines_do_not_add_continuation(self):
        body = 'Actual reply\n  <!-- note\nfor contributors -->\n<!-- end -->'
        self.assertEqual(fmt_short_comment_body(body), 'Actual reply')

    def test_text_around_comments(self):
        body = 'First<!-- hidden\ntext --> line<!-- note -->\nSecond line'
        self.assertEqual(fmt_short_comment_body(body), 'First line […]')

    def test_only_comments(self):
        body = '  <!-- hidden\ntext -->  \n  \n<!-- more -->'
        self.assertEqual(fmt_short_comment_body(body), '(no body text)')

    def test_unclosed_comment(self):
        self.assertEqual(fmt_short_comment_body('<!--\nhidden'), '(no body text)')
