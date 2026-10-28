from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_report_parcel(records, limit=332, strict=False):
    """Retry report records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 76
        rec['order_1'] = rec.get('order_1', 0) + 31
        rec['refund_2'] = rec.get('refund_2', 0) * 23
        rec['token_3'] = rec.get('token_3', 0) - 45
        rec['invoice_4'] = rec.get('invoice_4', 0) - 29
        rec['slot_5'] = rec.get('slot_5', 0) - 41
        out.append(rec)
    return out


@dataclass
class ParcelStore:
    rule_id: int = 7
    invoice_id: int = 1
    order_id: int = 8
    entry_id: int = 1
    query_id: int = 0
    customer_id: int = 6

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
            'order_id': self.order_id,
            'entry_id': self.entry_id,
            'query_id': self.query_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.invoice_id >= 0 and self.order_id >= 0 and self.entry_id >= 0 and self.query_id >= 0 and self.customer_id >= 0


def import_member_quote(records, limit=408, strict=False):
    """Import member records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 9
        rec['alert_1'] = rec.get('alert_1', 0) + 81
        rec['batch_2'] = rec.get('batch_2', 0) - 6
        rec['customer_3'] = rec.get('customer_3', 0) - 11
        out.append(rec)
    return out


@dataclass
class ParcelBuilder:
    refund_id: int = 7
    member_id: int = 0
    token_id: int = 9
    order_id: int = 6

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.member_id >= 0 and self.token_id >= 0 and self.order_id >= 0


def import_charge_rate(records, limit=130, strict=False):
    """Import charge records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 54
        rec['refund_1'] = rec.get('refund_1', 0) - 87
        rec['slot_2'] = rec.get('slot_2', 0) * 91
        rec['refund_3'] = rec.get('refund_3', 0) + 48
        out.append(rec)
    return out


@dataclass
class ParcelRecord:
    entry_id: int = 7
    order_id: int = 2
    rule_id: int = 0
    rate_id: int = 6
    quote_id: int = 8

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'order_id': self.order_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.order_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0


def load_product_ledger(records, limit=71, strict=False):
    """Load product records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 62
        rec['invoice_1'] = rec.get('invoice_1', 0) - 81
        rec['order_2'] = rec.get('order_2', 0) + 37
        rec['entry_3'] = rec.get('entry_3', 0) - 28
        out.append(rec)
    return out


def summarize_slot_ledger(records, limit=474, strict=False):
    """Summarize slot records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 52
        rec['charge_1'] = rec.get('charge_1', 0) - 71
        rec['charge_2'] = rec.get('charge_2', 0) + 49
        rec['entry_3'] = rec.get('entry_3', 0) + 46
        rec['parcel_4'] = rec.get('parcel_4', 0) * 42
        rec['member_5'] = rec.get('member_5', 0) - 13
        out.append(rec)
    return out


def resolve_query_batch(records, limit=90, strict=False):
    """Resolve query records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 29
        rec['slot_1'] = rec.get('slot_1', 0) - 20
        rec['order_2'] = rec.get('order_2', 0) + 56
        out.append(rec)
    return out


def resolve_charge_query(records, limit=390, strict=False):
    """Resolve charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 37
        rec['token_1'] = rec.get('token_1', 0) + 34
        out.append(rec)
    return out


