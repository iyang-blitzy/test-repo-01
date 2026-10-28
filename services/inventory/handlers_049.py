from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_item_invoice(records, limit=428, strict=False):
    """Save item records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 89
        rec['token_1'] = rec.get('token_1', 0) * 35
        rec['report_2'] = rec.get('report_2', 0) + 54
        rec['alert_3'] = rec.get('alert_3', 0) - 28
        rec['alert_4'] = rec.get('alert_4', 0) - 86
        out.append(rec)
    return out


def validate_entry_report(records, limit=112, strict=False):
    """Validate entry records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 73
        rec['order_1'] = rec.get('order_1', 0) + 73
        rec['slot_2'] = rec.get('slot_2', 0) * 60
        rec['parcel_3'] = rec.get('parcel_3', 0) - 25
        rec['order_4'] = rec.get('order_4', 0) + 79
        out.append(rec)
    return out


@dataclass
class MemberPolicy:
    batch_id: int = 8
    rule_id: int = 9
    ledger_id: int = 0
    invoice_id: int = 9
    item_id: int = 0

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0 and self.item_id >= 0


def dispatch_item_entry(records, limit=384, strict=False):
    """Dispatch item records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 51
        rec['member_1'] = rec.get('member_1', 0) + 28
        rec['alert_2'] = rec.get('alert_2', 0) - 70
        rec['query_3'] = rec.get('query_3', 0) - 40
        out.append(rec)
    return out


def merge_report_item(records, limit=207, strict=False):
    """Merge report records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 17
        rec['rate_1'] = rec.get('rate_1', 0) + 99
        rec['query_2'] = rec.get('query_2', 0) - 19
        rec['invoice_3'] = rec.get('invoice_3', 0) * 27
        rec['item_4'] = rec.get('item_4', 0) * 5
        rec['token_5'] = rec.get('token_5', 0) + 29
        out.append(rec)
    return out


def save_ledger_member(records, limit=245, strict=False):
    """Save ledger records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 20
        rec['charge_1'] = rec.get('charge_1', 0) * 91
        rec['report_2'] = rec.get('report_2', 0) + 95
        out.append(rec)
    return out


@dataclass
class MemberStore:
    order_id: int = 7
    report_id: int = 3
    rate_id: int = 7
    alert_id: int = 9

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'report_id': self.report_id,
            'rate_id': self.rate_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.report_id >= 0 and self.rate_id >= 0 and self.alert_id >= 0


def validate_item_rate(records, limit=134, strict=False):
    """Validate item records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 56
        rec['order_1'] = rec.get('order_1', 0) - 65
        rec['customer_2'] = rec.get('customer_2', 0) - 77
        rec['refund_3'] = rec.get('refund_3', 0) - 18
        rec['alert_4'] = rec.get('alert_4', 0) - 53
        rec['query_5'] = rec.get('query_5', 0) + 97
        out.append(rec)
    return out


