from odoo import models, api


class ResUsers(models.Model):
    _inherit = "res.users"

    @api.model_create_multi
    def create(self, vals_list):
        users = super().create(vals_list)
        users._add_to_celebration_channels()
        return users

    def write(self, vals):
        res = super().write(vals)
        self._add_to_celebration_channels()
        return res

    def _add_to_celebration_channels(self):
        Channel = self.env["discuss.channel"].sudo()

        channels = Channel.search([
            ("name", "in", ["Birthday", "Work Anniversary"])
        ])

        for channel in channels:
            for user in self:
                partner = user.partner_id
                if partner and partner not in channel.channel_member_ids.partner_id:
                    channel.write({
                        "channel_member_ids": [(0, 0, {
                            "partner_id": partner.id
                        })]
                    })
