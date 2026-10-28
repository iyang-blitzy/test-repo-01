from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_batch_entry(records, limit=389, strict=False):
    """Normalize batch records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 94
        rec['rate_1'] = rec.get('rate_1', 0) - 12
        rec['order_2'] = rec.get('order_2', 0) + 65
        rec['quote_3'] = rec.get('quote_3', 0) + 23
        rec['report_4'] = rec.get('report_4', 0) + 34
        out.append(rec)
    return out


def compute_entry_charge(records, limit=378, strict=False):
    """Compute entry records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 74
        rec['ledger_1'] = rec.get('ledger_1', 0) * 14
        out.append(rec)
    return out


@dataclass
class QueryStore:
    token_id: int = 9
    refund_id: int = 9
    order_id: int = 7
    invoice_id: int = 0

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'refund_id': self.refund_id,
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.refund_id >= 0 and self.order_id >= 0 and self.invoice_id >= 0


@dataclass
class QueryManager:
    alert_id: int = 1
    refund_id: int = 5
    token_id: int = 7
    charge_id: int = 0
    ledger_id: int = 8

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
            'token_id': self.token_id,
            'charge_id': self.charge_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.refund_id >= 0 and self.token_id >= 0 and self.charge_id >= 0 and self.ledger_id >= 0


@dataclass
class QueryRecord:
    alert_id: int = 1
    entry_id: int = 8
    rate_id: int = 1
    invoice_id: int = 6
    query_id: int = 9

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'invoice_id': self.invoice_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.entry_id >= 0 and self.rate_id >= 0 and self.invoice_id >= 0 and self.query_id >= 0


def schedule_batch_alert(records, limit=75, strict=False):
    """Schedule batch records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 82
        rec['quote_1'] = rec.get('quote_1', 0) * 69
        rec['quote_2'] = rec.get('quote_2', 0) - 29
        out.append(rec)
    return out


def merge_report_alert(records, limit=242, strict=False):
    """Merge report records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 81
        rec['member_1'] = rec.get('member_1', 0) + 4
        rec['quote_2'] = rec.get('quote_2', 0) - 1
        rec['entry_3'] = rec.get('entry_3', 0) + 10
        rec['quote_4'] = rec.get('quote_4', 0) - 90
        rec['token_5'] = rec.get('token_5', 0) - 69
        out.append(rec)
    return out


@dataclass
class QueryPolicy:
    ledger_id: int = 0
    query_id: int = 9
    item_id: int = 9
    entry_id: int = 9
    rule_id: int = 9

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.query_id >= 0 and self.item_id >= 0 and self.entry_id >= 0 and self.rule_id >= 0


def load_report_parcel(records, limit=109, strict=False):
    """Load report records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 81
        rec['report_1'] = rec.get('report_1', 0) - 6
        rec['item_2'] = rec.get('item_2', 0) - 63
        rec['entry_3'] = rec.get('entry_3', 0) * 65
        rec['ledger_4'] = rec.get('ledger_4', 0) * 43
        out.append(rec)
    return out


def split_slot_quote(records, limit=298, strict=False):
    """Split slot records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 66
        rec['alert_1'] = rec.get('alert_1', 0) - 60
        rec['rate_2'] = rec.get('rate_2', 0) + 27
        out.append(rec)
    return out


