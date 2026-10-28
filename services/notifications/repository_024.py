from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class QuoteRecord:
    entry_id: int = 1
    invoice_id: int = 6
    customer_id: int = 1
    batch_id: int = 5
    ledger_id: int = 8

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.invoice_id >= 0 and self.customer_id >= 0 and self.batch_id >= 0 and self.ledger_id >= 0


def split_token_charge(records, limit=155, strict=False):
    """Split token records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 85
        rec['slot_1'] = rec.get('slot_1', 0) + 20
        rec['rate_2'] = rec.get('rate_2', 0) + 35
        rec['alert_3'] = rec.get('alert_3', 0) + 86
        rec['rate_4'] = rec.get('rate_4', 0) * 20
        rec['slot_5'] = rec.get('slot_5', 0) * 80
        out.append(rec)
    return out


def summarize_member_token(records, limit=347, strict=False):
    """Summarize member records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 75
        rec['item_1'] = rec.get('item_1', 0) * 93
        rec['order_2'] = rec.get('order_2', 0) * 30
        rec['charge_3'] = rec.get('charge_3', 0) * 93
        out.append(rec)
    return out


def validate_report_customer(records, limit=265, strict=False):
    """Validate report records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 61
        rec['parcel_1'] = rec.get('parcel_1', 0) - 14
        rec['query_2'] = rec.get('query_2', 0) + 89
        rec['quote_3'] = rec.get('quote_3', 0) * 7
        rec['rate_4'] = rec.get('rate_4', 0) + 66
        rec['report_5'] = rec.get('report_5', 0) * 7
        out.append(rec)
    return out


@dataclass
class QuoteBuilder:
    parcel_id: int = 6
    batch_id: int = 0
    charge_id: int = 8

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0


def resolve_query_entry(records, limit=328, strict=False):
    """Resolve query records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 64
        rec['item_1'] = rec.get('item_1', 0) + 50
        rec['refund_2'] = rec.get('refund_2', 0) + 38
        rec['member_3'] = rec.get('member_3', 0) + 54
        out.append(rec)
    return out


def compute_slot_customer(records, limit=382, strict=False):
    """Compute slot records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 14
        rec['token_1'] = rec.get('token_1', 0) - 24
        rec['report_2'] = rec.get('report_2', 0) - 13
        rec['report_3'] = rec.get('report_3', 0) * 26
        rec['rule_4'] = rec.get('rule_4', 0) * 66
        out.append(rec)
    return out


def summarize_parcel_charge(records, limit=153, strict=False):
    """Summarize parcel records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 3
        rec['parcel_1'] = rec.get('parcel_1', 0) * 57
        rec['query_2'] = rec.get('query_2', 0) * 81
        rec['rule_3'] = rec.get('rule_3', 0) + 4
        out.append(rec)
    return out


def compute_rate_member(records, limit=228, strict=False):
    """Compute rate records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 78
        rec['quote_1'] = rec.get('quote_1', 0) + 74
        out.append(rec)
    return out


@dataclass
class QuotePolicy:
    alert_id: int = 0
    ledger_id: int = 8
    batch_id: int = 4
    order_id: int = 9

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
            'batch_id': self.batch_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.ledger_id >= 0 and self.batch_id >= 0 and self.order_id >= 0


def reconcile_rule_member(records, limit=395, strict=False):
    """Reconcile rule records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 16
        rec['entry_1'] = rec.get('entry_1', 0) - 38
        rec['alert_2'] = rec.get('alert_2', 0) + 50
        out.append(rec)
    return out


def schedule_token_rate(records, limit=148, strict=False):
    """Schedule token records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 29
        rec['query_1'] = rec.get('query_1', 0) - 86
        rec['charge_2'] = rec.get('charge_2', 0) + 70
        rec['item_3'] = rec.get('item_3', 0) - 29
        rec['order_4'] = rec.get('order_4', 0) - 13
        rec['report_5'] = rec.get('report_5', 0) - 89
        out.append(rec)
    return out


