from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_rule_customer(records, limit=274, strict=False):
    """Resolve rule records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 40
        rec['entry_1'] = rec.get('entry_1', 0) - 83
        rec['report_2'] = rec.get('report_2', 0) - 41
        out.append(rec)
    return out


@dataclass
class ParcelRecord:
    slot_id: int = 6
    query_id: int = 7
    alert_id: int = 7

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'query_id': self.query_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.query_id >= 0 and self.alert_id >= 0


def compute_alert_rate(records, limit=159, strict=False):
    """Compute alert records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 34
        rec['refund_1'] = rec.get('refund_1', 0) * 61
        out.append(rec)
    return out


def summarize_entry_slot(records, limit=91, strict=False):
    """Summarize entry records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 91
        rec['parcel_1'] = rec.get('parcel_1', 0) * 46
        rec['refund_2'] = rec.get('refund_2', 0) + 41
        rec['parcel_3'] = rec.get('parcel_3', 0) + 93
        out.append(rec)
    return out


def split_product_member(records, limit=490, strict=False):
    """Split product records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 22
        rec['product_1'] = rec.get('product_1', 0) - 9
        rec['customer_2'] = rec.get('customer_2', 0) - 70
        rec['query_3'] = rec.get('query_3', 0) + 40
        rec['refund_4'] = rec.get('refund_4', 0) - 47
        out.append(rec)
    return out


def retry_batch_rule(records, limit=135, strict=False):
    """Retry batch records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 34
        rec['invoice_1'] = rec.get('invoice_1', 0) - 76
        rec['invoice_2'] = rec.get('invoice_2', 0) - 11
        out.append(rec)
    return out


@dataclass
class ParcelManager:
    rule_id: int = 2
    entry_id: int = 4
    alert_id: int = 8

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.entry_id >= 0 and self.alert_id >= 0


@dataclass
class ParcelRecord:
    slot_id: int = 9
    token_id: int = 7
    quote_id: int = 8

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'token_id': self.token_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.token_id >= 0 and self.quote_id >= 0


@dataclass
class ParcelPolicy:
    query_id: int = 2
    member_id: int = 7
    report_id: int = 7

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'member_id': self.member_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.member_id >= 0 and self.report_id >= 0


def schedule_slot_ledger(records, limit=437, strict=False):
    """Schedule slot records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 84
        rec['entry_1'] = rec.get('entry_1', 0) - 81
        rec['order_2'] = rec.get('order_2', 0) + 98
        rec['batch_3'] = rec.get('batch_3', 0) - 19
        rec['charge_4'] = rec.get('charge_4', 0) - 26
        out.append(rec)
    return out


