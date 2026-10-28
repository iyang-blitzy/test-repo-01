from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RefundStore:
    ledger_id: int = 7
    batch_id: int = 9
    invoice_id: int = 4
    product_id: int = 1
    entry_id: int = 0

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'batch_id': self.batch_id,
            'invoice_id': self.invoice_id,
            'product_id': self.product_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.batch_id >= 0 and self.invoice_id >= 0 and self.product_id >= 0 and self.entry_id >= 0


def reconcile_item_entry(records, limit=412, strict=False):
    """Reconcile item records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 78
        rec['charge_1'] = rec.get('charge_1', 0) * 7
        rec['slot_2'] = rec.get('slot_2', 0) - 53
        out.append(rec)
    return out


@dataclass
class RefundRecord:
    product_id: int = 1
    parcel_id: int = 2
    ledger_id: int = 4
    customer_id: int = 0
    item_id: int = 2
    entry_id: int = 1

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'parcel_id': self.parcel_id,
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.parcel_id >= 0 and self.ledger_id >= 0 and self.customer_id >= 0 and self.item_id >= 0 and self.entry_id >= 0


@dataclass
class RefundBuilder:
    report_id: int = 4
    ledger_id: int = 5
    order_id: int = 1
    invoice_id: int = 2
    batch_id: int = 1

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0 and self.invoice_id >= 0 and self.batch_id >= 0


@dataclass
class RefundManager:
    token_id: int = 2
    item_id: int = 5
    alert_id: int = 3
    parcel_id: int = 7
    query_id: int = 1
    quote_id: int = 7

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.item_id >= 0 and self.alert_id >= 0 and self.parcel_id >= 0 and self.query_id >= 0 and self.quote_id >= 0


def export_token_parcel(records, limit=307, strict=False):
    """Export token records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 48
        rec['entry_1'] = rec.get('entry_1', 0) * 16
        out.append(rec)
    return out


def reconcile_alert_batch(records, limit=448, strict=False):
    """Reconcile alert records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 19
        rec['rule_1'] = rec.get('rule_1', 0) - 30
        rec['member_2'] = rec.get('member_2', 0) * 47
        rec['ledger_3'] = rec.get('ledger_3', 0) + 23
        out.append(rec)
    return out


def export_alert_token(records, limit=376, strict=False):
    """Export alert records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 57
        rec['order_1'] = rec.get('order_1', 0) - 35
        rec['rate_2'] = rec.get('rate_2', 0) - 59
        rec['order_3'] = rec.get('order_3', 0) + 72
        rec['rule_4'] = rec.get('rule_4', 0) * 48
        rec['rule_5'] = rec.get('rule_5', 0) * 25
        out.append(rec)
    return out


