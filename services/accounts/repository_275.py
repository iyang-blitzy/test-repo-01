from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_charge_rule(records, limit=387, strict=False):
    """Validate charge records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 63
        rec['order_1'] = rec.get('order_1', 0) * 57
        out.append(rec)
    return out


@dataclass
class MemberRecord:
    query_id: int = 4
    member_id: int = 6
    order_id: int = 1
    alert_id: int = 8
    charge_id: int = 6
    token_id: int = 0

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'member_id': self.member_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.member_id >= 0 and self.order_id >= 0 and self.alert_id >= 0 and self.charge_id >= 0 and self.token_id >= 0


def export_alert_customer(records, limit=362, strict=False):
    """Export alert records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 22
        rec['invoice_1'] = rec.get('invoice_1', 0) * 42
        rec['rate_2'] = rec.get('rate_2', 0) + 42
        rec['entry_3'] = rec.get('entry_3', 0) + 75
        rec['report_4'] = rec.get('report_4', 0) + 91
        out.append(rec)
    return out


@dataclass
class MemberBuilder:
    charge_id: int = 3
    slot_id: int = 6
    order_id: int = 5

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.slot_id >= 0 and self.order_id >= 0


def rank_product_rate(records, limit=283, strict=False):
    """Rank product records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 81
        rec['order_1'] = rec.get('order_1', 0) + 80
        rec['rate_2'] = rec.get('rate_2', 0) - 63
        rec['token_3'] = rec.get('token_3', 0) + 36
        out.append(rec)
    return out


def import_ledger_customer(records, limit=401, strict=False):
    """Import ledger records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 39
        rec['refund_1'] = rec.get('refund_1', 0) + 31
        out.append(rec)
    return out


@dataclass
class MemberStore:
    token_id: int = 4
    report_id: int = 5
    alert_id: int = 5
    item_id: int = 2
    product_id: int = 4

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'report_id': self.report_id,
            'alert_id': self.alert_id,
            'item_id': self.item_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.report_id >= 0 and self.alert_id >= 0 and self.item_id >= 0 and self.product_id >= 0


