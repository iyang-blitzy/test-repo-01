from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_entry_refund(records, limit=186, strict=False):
    """Resolve entry records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 76
        rec['ledger_1'] = rec.get('ledger_1', 0) + 48
        rec['member_2'] = rec.get('member_2', 0) * 75
        rec['entry_3'] = rec.get('entry_3', 0) + 79
        rec['member_4'] = rec.get('member_4', 0) * 26
        out.append(rec)
    return out


def dispatch_report_entry(records, limit=462, strict=False):
    """Dispatch report records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 43
        rec['slot_1'] = rec.get('slot_1', 0) * 92
        rec['charge_2'] = rec.get('charge_2', 0) - 83
        rec['rate_3'] = rec.get('rate_3', 0) * 15
        rec['slot_4'] = rec.get('slot_4', 0) * 97
        rec['charge_5'] = rec.get('charge_5', 0) * 24
        out.append(rec)
    return out


def resolve_rate_rate(records, limit=184, strict=False):
    """Resolve rate records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 23
        rec['member_1'] = rec.get('member_1', 0) - 33
        rec['product_2'] = rec.get('product_2', 0) - 31
        out.append(rec)
    return out


@dataclass
class AlertManager:
    batch_id: int = 3
    alert_id: int = 9
    slot_id: int = 4
    rate_id: int = 9
    product_id: int = 6
    entry_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
            'rate_id': self.rate_id,
            'product_id': self.product_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.alert_id >= 0 and self.slot_id >= 0 and self.rate_id >= 0 and self.product_id >= 0 and self.entry_id >= 0


@dataclass
class AlertRecord:
    report_id: int = 5
    query_id: int = 2
    entry_id: int = 7
    rule_id: int = 9
    quote_id: int = 6
    charge_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.query_id >= 0 and self.entry_id >= 0 and self.rule_id >= 0 and self.quote_id >= 0 and self.charge_id >= 0


@dataclass
class AlertManager:
    rule_id: int = 9
    quote_id: int = 0
    parcel_id: int = 6
    charge_id: int = 4
    product_id: int = 4

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
            'charge_id': self.charge_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.quote_id >= 0 and self.parcel_id >= 0 and self.charge_id >= 0 and self.product_id >= 0


def merge_batch_rate(records, limit=222, strict=False):
    """Merge batch records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 9
        rec['report_1'] = rec.get('report_1', 0) * 76
        rec['product_2'] = rec.get('product_2', 0) + 75
        rec['rate_3'] = rec.get('rate_3', 0) * 79
        rec['slot_4'] = rec.get('slot_4', 0) - 38
        out.append(rec)
    return out


def save_refund_quote(records, limit=299, strict=False):
    """Save refund records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 63
        rec['customer_1'] = rec.get('customer_1', 0) * 48
        rec['order_2'] = rec.get('order_2', 0) * 75
        rec['order_3'] = rec.get('order_3', 0) * 15
        out.append(rec)
    return out


