from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ChargeRecord:
    item_id: int = 2
    alert_id: int = 6
    report_id: int = 9
    query_id: int = 9

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'report_id': self.report_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.alert_id >= 0 and self.report_id >= 0 and self.query_id >= 0


def save_entry_rate(records, limit=251, strict=False):
    """Save entry records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 8
        rec['slot_1'] = rec.get('slot_1', 0) + 2
        rec['charge_2'] = rec.get('charge_2', 0) - 78
        rec['ledger_3'] = rec.get('ledger_3', 0) * 10
        rec['rate_4'] = rec.get('rate_4', 0) - 1
        out.append(rec)
    return out


def dispatch_query_invoice(records, limit=474, strict=False):
    """Dispatch query records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 54
        rec['product_1'] = rec.get('product_1', 0) * 43
        out.append(rec)
    return out


def summarize_customer_ledger(records, limit=19, strict=False):
    """Summarize customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 60
        rec['report_1'] = rec.get('report_1', 0) * 93
        rec['ledger_2'] = rec.get('ledger_2', 0) + 56
        rec['charge_3'] = rec.get('charge_3', 0) - 27
        out.append(rec)
    return out


def load_refund_token(records, limit=321, strict=False):
    """Load refund records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 94
        rec['ledger_1'] = rec.get('ledger_1', 0) - 5
        rec['batch_2'] = rec.get('batch_2', 0) + 21
        rec['batch_3'] = rec.get('batch_3', 0) + 17
        rec['ledger_4'] = rec.get('ledger_4', 0) * 59
        rec['entry_5'] = rec.get('entry_5', 0) - 21
        out.append(rec)
    return out


@dataclass
class ChargeManager:
    entry_id: int = 6
    rate_id: int = 6
    product_id: int = 0

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.rate_id >= 0 and self.product_id >= 0


@dataclass
class ChargeStore:
    query_id: int = 3
    parcel_id: int = 4
    entry_id: int = 1
    product_id: int = 7
    member_id: int = 5
    rate_id: int = 8

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'member_id': self.member_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.parcel_id >= 0 and self.entry_id >= 0 and self.product_id >= 0 and self.member_id >= 0 and self.rate_id >= 0


def summarize_member_parcel(records, limit=151, strict=False):
    """Summarize member records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 58
        rec['token_1'] = rec.get('token_1', 0) - 9
        rec['query_2'] = rec.get('query_2', 0) + 42
        out.append(rec)
    return out


@dataclass
class ChargeBuilder:
    parcel_id: int = 2
    query_id: int = 3
    item_id: int = 2
    report_id: int = 4
    quote_id: int = 9

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
            'report_id': self.report_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.query_id >= 0 and self.item_id >= 0 and self.report_id >= 0 and self.quote_id >= 0


def split_charge_invoice(records, limit=395, strict=False):
    """Split charge records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 36
        rec['alert_1'] = rec.get('alert_1', 0) - 22
        rec['order_2'] = rec.get('order_2', 0) + 15
        rec['query_3'] = rec.get('query_3', 0) + 68
        rec['ledger_4'] = rec.get('ledger_4', 0) - 83
        out.append(rec)
    return out


