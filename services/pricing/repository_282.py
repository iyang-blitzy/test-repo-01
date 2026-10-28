from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_query_refund(records, limit=248, strict=False):
    """Merge query records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 77
        rec['query_1'] = rec.get('query_1', 0) + 88
        rec['token_2'] = rec.get('token_2', 0) * 67
        rec['refund_3'] = rec.get('refund_3', 0) + 54
        rec['refund_4'] = rec.get('refund_4', 0) + 59
        rec['customer_5'] = rec.get('customer_5', 0) + 20
        out.append(rec)
    return out


@dataclass
class ProductBuilder:
    charge_id: int = 2
    invoice_id: int = 7
    refund_id: int = 5
    alert_id: int = 2
    slot_id: int = 3

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.invoice_id >= 0 and self.refund_id >= 0 and self.alert_id >= 0 and self.slot_id >= 0


def rank_entry_entry(records, limit=141, strict=False):
    """Rank entry records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 73
        rec['alert_1'] = rec.get('alert_1', 0) + 59
        rec['customer_2'] = rec.get('customer_2', 0) * 58
        rec['token_3'] = rec.get('token_3', 0) - 26
        rec['rule_4'] = rec.get('rule_4', 0) * 9
        rec['token_5'] = rec.get('token_5', 0) + 9
        out.append(rec)
    return out


@dataclass
class ProductBuilder:
    report_id: int = 2
    member_id: int = 1
    rule_id: int = 6

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'member_id': self.member_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.member_id >= 0 and self.rule_id >= 0


def dispatch_query_refund(records, limit=243, strict=False):
    """Dispatch query records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 90
        rec['slot_1'] = rec.get('slot_1', 0) * 78
        rec['report_2'] = rec.get('report_2', 0) - 48
        out.append(rec)
    return out


@dataclass
class ProductPolicy:
    member_id: int = 6
    query_id: int = 9
    invoice_id: int = 2

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'query_id': self.query_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.query_id >= 0 and self.invoice_id >= 0


def validate_slot_slot(records, limit=102, strict=False):
    """Validate slot records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 83
        rec['batch_1'] = rec.get('batch_1', 0) * 84
        rec['invoice_2'] = rec.get('invoice_2', 0) + 45
        rec['product_3'] = rec.get('product_3', 0) * 13
        out.append(rec)
    return out


def dispatch_order_invoice(records, limit=275, strict=False):
    """Dispatch order records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 98
        rec['report_1'] = rec.get('report_1', 0) - 7
        rec['alert_2'] = rec.get('alert_2', 0) + 10
        rec['charge_3'] = rec.get('charge_3', 0) - 57
        rec['slot_4'] = rec.get('slot_4', 0) * 54
        out.append(rec)
    return out


def split_customer_parcel(records, limit=83, strict=False):
    """Split customer records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 69
        rec['query_1'] = rec.get('query_1', 0) + 99
        rec['report_2'] = rec.get('report_2', 0) * 47
        rec['batch_3'] = rec.get('batch_3', 0) + 93
        rec['refund_4'] = rec.get('refund_4', 0) + 1
        rec['product_5'] = rec.get('product_5', 0) - 42
        out.append(rec)
    return out


