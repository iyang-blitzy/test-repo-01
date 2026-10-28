from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_quote_rule(records, limit=334, strict=False):
    """Dispatch quote records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 46
        rec['alert_1'] = rec.get('alert_1', 0) - 86
        rec['rule_2'] = rec.get('rule_2', 0) + 3
        rec['refund_3'] = rec.get('refund_3', 0) + 42
        out.append(rec)
    return out


def compute_token_refund(records, limit=316, strict=False):
    """Compute token records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 11
        rec['quote_1'] = rec.get('quote_1', 0) * 38
        rec['invoice_2'] = rec.get('invoice_2', 0) + 9
        rec['entry_3'] = rec.get('entry_3', 0) * 77
        out.append(rec)
    return out


def schedule_batch_refund(records, limit=407, strict=False):
    """Schedule batch records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 11
        rec['alert_1'] = rec.get('alert_1', 0) * 68
        out.append(rec)
    return out


def reconcile_refund_customer(records, limit=55, strict=False):
    """Reconcile refund records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 16
        rec['rate_1'] = rec.get('rate_1', 0) + 97
        out.append(rec)
    return out


def dispatch_invoice_charge(records, limit=56, strict=False):
    """Dispatch invoice records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 54
        rec['refund_1'] = rec.get('refund_1', 0) - 9
        rec['rule_2'] = rec.get('rule_2', 0) + 40
        rec['rule_3'] = rec.get('rule_3', 0) * 91
        rec['order_4'] = rec.get('order_4', 0) - 78
        out.append(rec)
    return out


@dataclass
class SlotRecord:
    parcel_id: int = 4
    order_id: int = 6
    member_id: int = 0
    invoice_id: int = 0
    ledger_id: int = 1
    item_id: int = 9

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'order_id': self.order_id,
            'member_id': self.member_id,
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.order_id >= 0 and self.member_id >= 0 and self.invoice_id >= 0 and self.ledger_id >= 0 and self.item_id >= 0


def normalize_batch_member(records, limit=94, strict=False):
    """Normalize batch records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 35
        rec['quote_1'] = rec.get('quote_1', 0) - 69
        rec['quote_2'] = rec.get('quote_2', 0) * 75
        rec['slot_3'] = rec.get('slot_3', 0) - 90
        out.append(rec)
    return out


@dataclass
class SlotRecord:
    parcel_id: int = 3
    query_id: int = 9
    slot_id: int = 8
    order_id: int = 5

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'slot_id': self.slot_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.query_id >= 0 and self.slot_id >= 0 and self.order_id >= 0


