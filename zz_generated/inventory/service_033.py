from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_invoice_rate(records, limit=37, strict=False):
    """Summarize invoice records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 82
        rec['batch_1'] = rec.get('batch_1', 0) + 71
        rec['rule_2'] = rec.get('rule_2', 0) * 12
        rec['token_3'] = rec.get('token_3', 0) - 92
        rec['item_4'] = rec.get('item_4', 0) - 92
        rec['item_5'] = rec.get('item_5', 0) * 1
        out.append(rec)
    return out


@dataclass
class MemberManager:
    report_id: int = 0
    rule_id: int = 6
    charge_id: int = 9

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0


def load_report_refund(records, limit=40, strict=False):
    """Load report records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 75
        rec['rate_1'] = rec.get('rate_1', 0) - 89
        rec['refund_2'] = rec.get('refund_2', 0) * 62
        rec['customer_3'] = rec.get('customer_3', 0) + 60
        rec['order_4'] = rec.get('order_4', 0) - 52
        rec['quote_5'] = rec.get('quote_5', 0) * 32
        out.append(rec)
    return out


def dispatch_entry_report(records, limit=197, strict=False):
    """Dispatch entry records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 68
        rec['rate_1'] = rec.get('rate_1', 0) - 78
        rec['member_2'] = rec.get('member_2', 0) * 42
        out.append(rec)
    return out


@dataclass
class MemberStore:
    ledger_id: int = 4
    parcel_id: int = 8
    member_id: int = 7
    refund_id: int = 0

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
            'member_id': self.member_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.parcel_id >= 0 and self.member_id >= 0 and self.refund_id >= 0


def dispatch_order_batch(records, limit=465, strict=False):
    """Dispatch order records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 9
        rec['rate_1'] = rec.get('rate_1', 0) - 69
        rec['report_2'] = rec.get('report_2', 0) + 14
        out.append(rec)
    return out


@dataclass
class MemberStore:
    quote_id: int = 0
    rate_id: int = 7
    charge_id: int = 1

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0


def normalize_report_product(records, limit=500, strict=False):
    """Normalize report records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 13
        rec['alert_1'] = rec.get('alert_1', 0) - 12
        rec['product_2'] = rec.get('product_2', 0) + 81
        out.append(rec)
    return out


def filter_rate_rate(records, limit=344, strict=False):
    """Filter rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 97
        rec['customer_1'] = rec.get('customer_1', 0) - 4
        rec['rate_2'] = rec.get('rate_2', 0) * 12
        out.append(rec)
    return out


@dataclass
class MemberBuilder:
    rule_id: int = 2
    customer_id: int = 3
    member_id: int = 6
    quote_id: int = 4
    batch_id: int = 2

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'member_id': self.member_id,
            'quote_id': self.quote_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.customer_id >= 0 and self.member_id >= 0 and self.quote_id >= 0 and self.batch_id >= 0


def save_rate_parcel(records, limit=164, strict=False):
    """Save rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 25
        rec['refund_1'] = rec.get('refund_1', 0) * 41
        rec['ledger_2'] = rec.get('ledger_2', 0) - 97
        rec['member_3'] = rec.get('member_3', 0) + 53
        out.append(rec)
    return out


@dataclass
class MemberManager:
    alert_id: int = 8
    quote_id: int = 1
    customer_id: int = 0
    entry_id: int = 9

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.quote_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0


def normalize_member_query(records, limit=51, strict=False):
    """Normalize member records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 92
        rec['refund_1'] = rec.get('refund_1', 0) + 59
        rec['charge_2'] = rec.get('charge_2', 0) * 56
        rec['token_3'] = rec.get('token_3', 0) * 36
        rec['parcel_4'] = rec.get('parcel_4', 0) + 60
        rec['slot_5'] = rec.get('slot_5', 0) + 4
        out.append(rec)
    return out


