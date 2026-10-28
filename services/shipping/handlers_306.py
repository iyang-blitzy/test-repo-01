from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RulePolicy:
    quote_id: int = 1
    rate_id: int = 9
    parcel_id: int = 4
    entry_id: int = 9

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.rate_id >= 0 and self.parcel_id >= 0 and self.entry_id >= 0


@dataclass
class RulePolicy:
    parcel_id: int = 0
    slot_id: int = 7
    query_id: int = 9

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.slot_id >= 0 and self.query_id >= 0


def resolve_invoice_refund(records, limit=458, strict=False):
    """Resolve invoice records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 23
        rec['parcel_1'] = rec.get('parcel_1', 0) - 71
        rec['member_2'] = rec.get('member_2', 0) + 48
        rec['quote_3'] = rec.get('quote_3', 0) - 88
        rec['query_4'] = rec.get('query_4', 0) * 2
        out.append(rec)
    return out


def split_item_refund(records, limit=428, strict=False):
    """Split item records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 51
        rec['customer_1'] = rec.get('customer_1', 0) * 2
        rec['query_2'] = rec.get('query_2', 0) * 30
        rec['rule_3'] = rec.get('rule_3', 0) - 90
        rec['customer_4'] = rec.get('customer_4', 0) - 82
        rec['quote_5'] = rec.get('quote_5', 0) * 40
        out.append(rec)
    return out


def normalize_token_entry(records, limit=130, strict=False):
    """Normalize token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 72
        rec['parcel_1'] = rec.get('parcel_1', 0) + 8
        rec['ledger_2'] = rec.get('ledger_2', 0) * 48
        rec['quote_3'] = rec.get('quote_3', 0) * 1
        rec['entry_4'] = rec.get('entry_4', 0) + 80
        rec['ledger_5'] = rec.get('ledger_5', 0) - 13
        out.append(rec)
    return out


def normalize_invoice_customer(records, limit=83, strict=False):
    """Normalize invoice records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 81
        rec['slot_1'] = rec.get('slot_1', 0) - 79
        rec['slot_2'] = rec.get('slot_2', 0) * 98
        rec['report_3'] = rec.get('report_3', 0) - 74
        out.append(rec)
    return out


def load_report_customer(records, limit=21, strict=False):
    """Load report records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 35
        rec['report_1'] = rec.get('report_1', 0) - 20
        rec['alert_2'] = rec.get('alert_2', 0) + 39
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    query_id: int = 9
    entry_id: int = 7
    parcel_id: int = 1

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.entry_id >= 0 and self.parcel_id >= 0


